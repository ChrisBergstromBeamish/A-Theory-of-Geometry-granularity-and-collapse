# HOLD-DERIVE-P: hand-back

**State (Sun 6 Dec 2026, 20:17 to 20:46 PST, by `date`).** THEORY_COMMON read; GR_PROMPT.md read. DONE: the four derivations the pre-proof gate found owed (R488, R524, R526, R723), each in the general case first, in its document's `derive\` folder with a state line and exact check scripts beside it (all ALL CHECKS PASS); the four cards in `proof_cards\` updated in place (each says what changed); every card statement compiled in scratch with `lake env lean` in `LEAN\patterns\` (files in `LEAN\patterns_codex2\hold_derive_p\`; axioms `propext`, `Classical.choice`, `Quot.sound` only); `check_words.py` clean on all nine files (0 hits in our own sentences). NEXT: an independent check (T2) of each derivation; the gate run again on the four cards. Not done, by the brief: no edit to the registry, FROZEN.json, the register or any page; no `lake build`; no root file touched; no sub-agent, no Codex. Read about 0.5 MB in all, most at the lines used.

## Per row

### R488 COLOUR-OC-COMPUTE (DERIVE-COLOUR-C6 w9)
- **Derivation:** `docs\space-colour\derive\DERIVE-COLOUR-OC-COMPUTE.md`; script `docs\space-colour\derive\scripts\colour_oc_compute.py` (+ `_output.txt`).
- **Result.** General (every finite set of spaces, every set of wholes, every colour Form): on D-JOINT with PRODUCT-RETURN a whole passes exactly when the inverse of its other returns' product ρ is a value of the colour multiplier; two observed wholes with different ρ exclude every one-valued colour Form. On file: the electric return is 1 on every observed whole; the spin's 2π turn returns (−1)^{2J} on reading T1 (sign outside the trip's factor) and 1 on T2 (TRIP-SIGN) and T3 (TRIP-CLOSED). So: **on T1 with the four other spaces' returns equal on the compared wholes, yes**: OC-10 alone (proton 2j = 1 against the pions) and OC-11 alone (deuteron against helium-3; roster rows 27 against 46) exclude every Form whose colour multiplier takes one value only, and each observed whole then needs the colour return (−1)^{2J} = (−1)^B. **On T2 or T3 with the four others 1, no**: the Form with multiplier 1 passes both. **If any of the four other spaces can carry every phase on an observed whole, no Form is excluded.**
- **Not yet understood (exactly):** which reading of one trip holds on the spin's 2π turn (T1, T2, T3); the returns of K_F, K_I, K_G, K_E on an observed whole (which cycle enters; K-X.1 NOT FIXED). Nothing offered to close them.
- **Card:** `proof_cards\R488_COLOUR-OC-COMPUTE.md` (written from "none until the computation"): `joint_admits_iff`, `constant_admits_all_iff`, `constant_excluded` (GENERAL), `parity_excludes_constant`, `unit_rest_admits_one` (instances, hypotheses carried). Root proposed beside `CollapseFromObservation\DomainReadings.lean` (where `DJoint` lives) rather than beside `Colour.lean`; either works. **LIKELY** (scratch `ColourOcCompute.lean`).

### R524 `registered_sector` (clause (iv))
- **Derivation:** `docs\space-charge-coupling\derive\DERIVE-REGISTERED-SECTOR.md`; script `...\derive\scripts\registered_sector.py`.
- **Result.** For every continuous forcing density f on K_E's Form: J̇_{E,θ} = −⟨f, w_θ⟩. The forced response along h_a: z forced, the second profile of degree n and every other harmonic free, the energy split with no cross term, and J̇ = −F z_a with z_a = n z₂. For every C¹ interaction of any number of registered profiles and marks, with the marks held: **J̇_{E,θ} + Σ τ = −𝒟U** (𝒟U the change of U under a common turn of the wave and every mark), so the balance holds exactly when U is unchanged by that common turn; EQP4's is (I-ec's printed τ_a, τ_b, J̇ recovered). J = 0 on every one-profile wave; (c_E/R_E)|J| ≤ H_E.
- **Not yet understood:** nothing in the mathematics; what holds the marks (EQP5, UNTRACED) for the physical reading of τ.
- **Card:** `proof_cards\R524_registered_sector.md`, (iv) stated as (iv-1) to (iv-6). G2: (iv-1) is `colour_J_power` (twisted loop) at the periodic return: the card proposes one `loop_J_power` for both returns (the periodic case compiled in scratch, `LoopJPower.lean`). **LIKELY.**

### R526 `receiver_rows_from_forward` (clause (iii))
- **Derivation:** `docs\space-charge-coupling\derive\DERIVE-RECEIVER-ROWS.md`; script `...\derive\scripts\receiver_rows.py`.
- **Result.** (i) the log-derivative matrix of the five forward equations is computed equal to `ecDesign` (det 1, rank 5); (ii) the inverses. (iii) Every reading that uses neither an internal ruler nor an amplitude channel depends on the five constants only through **c_E/R_E, κ_E/η² and g** (the fibres of that map are exactly the orbits of the two changes of standards), and each of the three is reached; the display obeys (κ_E/η²)(ẍ + ω_n²x) = −J_Q∂_xΩ̃ for every member written in the display (EQP4: −g q q_s λ C cos x); rank 3, kernel = the two changes; only ω_n's forward row lies in the span; uncalibrated source or envelope leaves only g q_s λ.
- **Not yet understood:** whether an internal ruler and an amplitude channel exist as instruments (the appendix's own sentence); no measurement on file.
- **Card:** `proof_cards\R526_receiver_rows_from_forward.md`, (iii) as (iii-a) to (iii-e). **LIKELY** (scratch `ReceiverRows.lean`).

### R723 `route_b_counter`
- **Derivation:** `docs\quark-down\derive\DERIVE-ROUTE-B-COUNTER.md`; script `docs\quark-down\derive\scripts\route_b_counter.py`.
- **Result.** On H-ADD one reading r at position k₀ fixes q_u = (r + k₀)/N, q_d = (r + k₀ − N)/N (every N, k₀, r); NUCLEON-ADD keeps exactly N(P + 1) = 3(r + k₀). Instance (the Δ readings 2, 1, 0, −1; P = 1): the class allows **exactly the rational q_d in (−1, 0)** (each at infinitely many N), so the four Δ readings alone do not fix q_d; the proton's reading keeps **exactly the families with 3 ∣ N and k₀ = 2N/3 − 2**, all at (2/3, −1/3): it fixes the shares, not N. The witnesses on file are instances.
- **Not yet understood:** nothing in the mathematics; N = 3 rests on DN_exhaust (UNTRACED, search coverage not supplied).
- **Card:** `proof_cards\R723_route_b_counter.md`, six statements. **LIKELY** (scratch `RouteBCounter.lean`).

## Unreviewed laws and imports the results rest on
R488: PRODUCT-RETURN, Q-READ, M1 (OPL-0177), TRIP-SIGN, TRIP-CLOSED (UNTRACED), B (IMPORT, one sentence); D-JOINT a DEFINITION whose standing is EP-12. R524, R526: EQP2 to EQP4 (UNTRACED), canonical evolution (IMPORT); EQP5 for τ's reading. R723: H-ADD, NUCLEON-ADD, DN_exhaust (UNTRACED). No item of A3 used; nothing of the first paper.

## For Codex
The Lean drafts of the four cards (pure mathematics; not general relativity; nothing against textbook physics: `CODEX_CLAUDE_DIVISION.md` section 1), after the gate, from the cards' pseudo code; the scratch files above show each compiles.

## For the author
None. Every open item above is stated as not yet understood, with the searches in each derivation's section 1; no question is his to decide here.

## Tokens
About 200 000 (an estimate: no meter is available to this agent).
