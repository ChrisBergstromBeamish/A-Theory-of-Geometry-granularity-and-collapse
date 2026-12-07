# DERIVE-COLOUR-OC-COMPUTE: on D-JOINT, whether the measured whole spins (OC-10) or the census J parities (OC-11) exclude a colour Form whose colour multiplier takes one value only (R488; DERIVE-COLOUR-C6 w9)

**State: CHECKED AND FIXED, Sunday 6 December 2026, fixed 21:30 to 21:45 PST (by `date`; FIX-HOLD-P).** THEORY_COMMON read. Checked by CHECK-HOLD-P (`reviews\CHECK-HOLD-P.md`, section 1): every statement agrees, two after correction; none does not agree. Its six corrections C488-1 to C488-6 applied in its words, each marked [Fix C488-n] where it places it (C488-6 in the card); its two objections for R488 added to section 11 [Fix §5]; no narrowing for R488 (the check's section 6), and none added. Section 12 lists each change, the places left as written and the candidates for the next check. The unreviewed laws and imports the results rest on are unchanged: D-JOINT (DEFINITION, EP-12), PRODUCT-RETURN, Q-READ, M1 = OPL-0177, TRIP-SIGN, TRIP-CLOSED (UNTRACED), B (IMPORT, one sentence). Scripts after the fix: `scripts\colour_oc_compute.py` ALL CHECKS PASS, output byte-identical to the stored one; the check's `r488_check.py` ALL CHECKS PASS, byte-identical; the card's statements compiled again (`LEAN\patterns_codex2\fix_hold_p\FixR488.lean`, standard axioms only). The card's gate line: re-gate: GO (CHECK-HOLD-P). `GR\project\tools\check_words.py` after the fix: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words, on this file and on the card. NEXT: the gate run again on the card.

**State as first written (HOLD-DERIVE-P), kept as the record: (Sun 6 Dec 2026, written 20:42 to 20:45 PST, by `date`; HOLD-DERIVE-P).** THEORY_COMMON read. GR_PROMPT.md read (no conservation statement of A3, clock rate, gravity or causal boundary is used). DONE: the computation the pre-proof gate found owed for R488 (`reviews\PRE-PROOF-GATE-W1.json`, R488: "none until the computation (a card only for what it shows)"; the computation is DERIVE-COLOUR-C6's w9), in the general case first; exact checks `scripts\colour_oc_compute.py` (output beside it: ALL CHECKS PASS); the card's statements compiled in scratch (`LEAN\patterns_codex2\hold_derive_p\ColourOcCompute.lean`, `lake env lean`, standard axioms only); the card `proof_cards\R488_COLOUR-OC-COMPUTE.md` completed in place, for what the computation shows. NEXT: the independent check (T2); the gate run again on the card. No register, registry, FROZEN.json or page edited; no `lake build`.

**Read, with the version.** `specs\THEORY_COMMON.md` whole; `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md` whole; `specs\PRE_PROOF_GATE.md`; `specs\THEORY_STEP_BRIEFS.md` T1; the model `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`. The gate's entry for R488; the register's row R488. `docs\space-colour\derive\DERIVE-COLOUR-C6.md` sections 0 to 4 (Steps 1 to 6), section 7's w9; `docs\space-colour\reviews\CHECK-COLOUR-C6.md` Test 2. AX (`LEAN\patterns\reports\unified\axioms_premises\`): `OBSERVATIONS_v0.1.md` rows OC-10, OC-11; `DEFINITIONS_ATTRIBUTES_v0.1.md` lines 222 to 236 (SP1 to SP5); `OBJECT_GRANULARITY_v0.1.md` rows K-S.14, K-X.1; `AXIOMS_AND_PREMISES_v0.3.md` rows N16, N17 (by search). `docs\space-spin\SPEC.md` line 42 (3.6). Lean (read, not changed), ROOT-L: `collapse\collapse-from-observation\CollapseFromObservation\DomainReadings.lean` whole (`DSpace`, `DJoint`, `ProductReturn`, `product_joint_only_iff`, `phase_joint_only_iff`); `DomainWaves.lean` lines 140 to 214 (`colour_line_sign`, `electric_colour_joint_only`, `two_negative_returns`); `DOMAIN.md` sections 3 and 4; `particle-patterns\ParticlePatterns\Confinement.lean` lines 1 to 120; `Patterns\Finite\Algebra.lean` lines 530 to 560 (`spin_character_parity`); `Patterns\Finite\Roster.lean` lines 360 to 395 (`roster_spin_counts`, `roster_spin_parity`). About 160 KB. Nothing of the first paper is used.

---

## 0. The result in brief

On D-JOINT with PRODUCT-RETURN (a whole stands when the product of its spaces' returns is 1; both UNTRACED):

1. **General statement (every number of spaces, every set of wholes, every colour Form).** Let a colour Form's multiplier take the values of a set M. A whole whose other returns multiply to ρ passes exactly when **ρ⁻¹ ∈ M** (G-1). A Form whose multiplier takes one value c passes every whole of a set 𝒲 exactly when **ρ(W) = c⁻¹ for every W ∈ 𝒲** (G-2); so two observed wholes with different ρ exclude **every** Form whose colour multiplier takes one value only (G-3), and if ρ is the same on every observed whole, exactly one such Form passes them all, c = ρ⁻¹.
2. **What OC-10 and OC-11 give ρ.** On every observed whole the electric return is 1 (whole charges, OC-1, on the electric whole turn with Q-READ). The spin return on its 2π turn (which returns the profiles times (−1)^{2J}, K-S.14, SP3) is, by the three readings of one trip on a turn that returns −1 (as DERIVE-COLOUR-C6 Step 2 (vi) writes them for colour): **T1 (the sign outside the trip's factor): (−1)^{2J}; T2 (TRIP-SIGN): 1; T3 (TRIP-CLOSED, the 4π run): 1.** The returns of the other four spaces (flavour, inertia, gravitational coupling, charge coupling) on an observed whole are not on file.
3. **The answer, reading by reading.**
   - **On T1, with the four other returns the same on two observed wholes of opposite parity of 2J: yes, excluded.** OC-10 alone excludes every Form whose colour multiplier takes one value only: the proton (2j = 1) needs the colour return −ρ₀⁻¹ and the pions (2j = 0) need +ρ₀⁻¹ (ρ₀ the four others' product). [Fix C488-3] OC-11 alone excludes it too: the deuteron (J = 1) against helium-3 (J = 1/2). Among the 73 rows of the frozen roster table with a definite J label (T226, `roster_spin_counts`; the domain of OC-10's regularity BN-E03), 27 rows need one sign and 46 the other (rows, not distinct wholes: 33 distinct entries, 17 at integer J and 16 at half-integer J); OC-11's own census rows (the J parities by net quark number) hold both parities as well. With the four others' returns 1, the colour return each observed whole needs is **(−1)^{2J}, which is (−1)^B** on every hadron with measured spin (OC-10's regularity, `roster_spin_parity`): [Fix C488-2] with OTHERS-ONE, the Forms that pass every observed whole are exactly those whose multiplier set contains both 1 and −1 (G-1; both parities of 2J are observed); every Form whose multiplier takes every phase (C0, C+) is among them.
   - **On T2 or T3, with the four other returns 1: no.** Every observed whole needs the colour return 1; the Form with multiplier 1 passes OC-10 and OC-11 both (on NO-TURN-ONE, below, that is the Form with no turn), and a one-valued Form with c ≠ 1 is excluded by any one observed whole (OC-1 already).
   - **If any of the four other spaces can carry every phase on an observed whole (its reading there not fixed by an observation): no colour Form is excluded by that whole,** whatever the reading of the spin's trip.
4. **What is not yet understood (exactly):** which reading of one trip holds on the spin's 2π turn (T1, T2 or T3: TRIP-SIGN and TRIP-CLOSED are UNTRACED, the same open readings as on colour's circuit); and the returns of K_F, K_I, K_G and K_E on an observed whole (which cycle of each enters the joint return, K-X.1 NOT FIXED; whether its reading on the whole is fixed). The computation gives the answer under each, and nothing more.

What the results rest on that is not reviewed: D-JOINT (DEFINITION; which domain is physical: not yet understood, EP-12) and PRODUCT-RETURN (UNTRACED) for every item; for item 2: Q-READ (UNTRACED), K-S.14 = M1 = OPL-0177 (UNTRACED), TRIP-SIGN and TRIP-CLOSED (UNTRACED) where named; B, the classification's baryon number (IMPORT), only in the sentence "which is (−1)^B". Item 1 rests on D-JOINT and PRODUCT-RETURN alone.

---

## 1. The author's words (HINT, word for word) and his setup

- The author (30 November 2026, msg_865), as `DomainReadings.lean` quotes it: "The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future. There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave) can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea."
- The author (30 November 2026, msg_902), as `Confinement.lean` quotes it: "this probably explains why some particles can't exist on their own (they carry part of a standing wave if they do)."
- The author (30 November 2026, msg_937), as DERIVE-COLOUR-C6 quotes it: "We don't get to make this decision. It's what the math and observations tell us."

**His setup, stated before any calculation (PREMISE_RULE 10).** The colour Form is chosen by constraints (msg_1045, msg_937), by mathematics and observations. msg_865 allows two readings of which wave makes its own trips: each space's complete wave (D-SPACE) and the complete joint wave (D-JOINT), "frequency components cancel in that one wave but are carried by other internal spaces". DERIVE-COLOUR-C6 showed that on D-SPACE no observation on file selects the colour Form, and on D-JOINT none selects among the Forms whose colour multiplier takes every phase; it left w9 open: on D-JOINT, do OC-10 or OC-11 exclude a Form whose colour multiplier takes one value only? This derivation computes that, and changes nothing in the setup: no space is joined to another beyond the product of returns that D-JOINT with PRODUCT-RETURN already names, and nothing is said of how the spaces sit beside each other.

Searched (both archives, `git grep -n -i --no-index`): `standing wave in all internal`, `carried by other internal` (msg_865), `can't exist on their own` (msg_902), `get to make this decision` (msg_937). Catalog: searched "on D-JOINT a colour Form whose multiplier takes one value only excluded by the measured whole spins"; nearest: DER:space-colour/DERIVE-COLOUR-C6:w9 (the question itself, `DERIVE-COLOUR-C6.md`:336); Statement G-A (:163). "census J parities exclude colour turn product of returns"; nearest: G-A, w9, MSG:902. "which cycle each space contributes to the joint return PRODUCT-RETURN spin return on a 2 pi turn"; nearest: DER:object-granularity/DERIVE-OPT:PRODUCT-RETURN (UNTRACED), MSG:902, MSG:865. "returns of flavour inertia gravitational coupling charge coupling on an observed whole"; nearest: SPEC:pattern-overview:S1, `same_lattice_up_to_unit`, `dJoint_iff_trip_wave`. None holds the computation or the two items of section 7 as settled: the gate's check 4 is re-confirmed.

---

## 2. Premises, labels and the law list

| Premise | Where it is used | Label and source |
|---|---|---|
| D-JOINT: the whole stands when its joint return is 1 (`DJoint whole := whole = 1`) | every item | DEFINITION (`DomainReadings.lean`); which of D-SPACE and D-JOINT is physical: not yet understood (EP-12; K-X.1 NOT FIXED) |
| PRODUCT-RETURN: the joint return is the product of the spaces' returns (`ProductReturn u whole := whole = ∏ u a`) | every item | UNTRACED (N17; `DOMAIN.md`: "Listed for the author's review") |
| No observation gives a whole's colour reading (CB1), so its colour return is free within the Form's set M | item 1 | OBSERVED as an absence (DEF C-1: CB1 "None known"); DERIVE-COLOUR-C6 Step 1 |
| An observed whole stands (it is observed) | items 1, 3 | OBSERVED (OC-10, OC-11 list observed wholes) |
| The electric return of a whole of whole charge Q is e^{2πiQ} = 1 | item 2 | OBSERVED charges (OC-1); TURN-Q (selected by observation, SEL-01); Q-READ (one proton charge is one least electric return): UNTRACED |
| The spin's 2π turn returns the profiles of degree ℓ = 2j times (−1)^ℓ | item 2 | DERIVED in the spin document (SP3; `space-spin` 3.6: T_{2π} = (−1)^ℓ = (−1)^k); `spin_character_parity` PROVED; the turn as a physical turn: M1 = OPL-0177 = K-S.14, UNTRACED |
| The one-trip readings on a turn that returns −1: T1 sign outside the trip's factor; T2 TRIP-SIGN; T3 TRIP-CLOSED | item 2 | [Fix C488-1] T1: the AXIOM's math (AXW, A = 2πJ for a turn with reading J) with one trip read as once round and the sign outside the trip's factor; for a turn that returns −1 the axiom leaves open what one trip is, so which of T1, T2, T3 holds is not yet understood (section 7 item 1) (DERIVE-COLOUR-C6 Step 2 (vi)); TRIP-SIGN, TRIP-CLOSED UNTRACED |
| The measured whole spins: 2j = 1 for the proton and neutron, 0 for three pions | item 3 | OBSERVED (OC-10; the neutron's J through a QED model, IMPORT; the proton's and pions' OBSERVED) |
| The census J parities; the deuteron, helium-3, helium-4 spins (J = 1, 1/2, 0) | item 3 | OBSERVED (OC-11; the light-nucleus spins CITED) |
| The roster's measured-spin rows: 24 at J = 0, 36 at 1/2, 3 at 1, 10 at 3/2 | item 3 | OBSERVED through the census (`roster_spin_counts`, PROVED on the frozen rows; the listing is IMPORT) |
| (−1)^{2J} = (−1)^B on hadrons with measured spin | item 3, one sentence | OBSERVED (OC-10, BN-E03; `roster_spin_parity` PROVED on the roster); B IMPORT |
| NO-TURN-ONE: a space whose Form has no turn contributes the return 1 to the product | item 3, the name "the Form with no turn" | UNTRACED (this derivation's reading; nothing rests on it except that name: every statement holds for every one value c) |
| OTHERS-EQUAL, OTHERS-ONE, OTHERS-FREE: the four other spaces' returns on the compared wholes are equal / are 1 / can take every phase | item 3, each where named | hypotheses of the statements (not on file: section 7) |

**Law list.**

| Law | Label | What rests on it | Disposition |
|---|---|---|---|
| PRODUCT-RETURN | UNTRACED | items 1 to 3 | already on the law list (N17; `DOMAIN.md`); every result here is stated *on PRODUCT-RETURN* |
| Q-READ | UNTRACED | the electric return 1 | already on the law list |
| M1 (OPL-0177): the internal turn is a registered laboratory turn | UNTRACED | the spin return | already on the law list (K-S.14) |
| TRIP-SIGN, TRIP-CLOSED | UNTRACED | the spin return on T2, T3 | already on the law list (DERIVE-COLOUR-C6) |
| NO-TURN-ONE | UNTRACED | the name only | listed here; no result rests on it |

**Unreviewed laws and imports the results rest on:** PRODUCT-RETURN (every item); Q-READ, M1, TRIP-SIGN, TRIP-CLOSED (item 2, where named); B (IMPORT) in one sentence; D-JOINT is a DEFINITION whose physical standing is not yet understood. No item of A3 is used.

---

## 3. Notation and the class

ι is any finite set of spaces with a named colour space C (the Geometry's seven are an instance; the number of spaces is not used). A whole W has returns u_a(W) on each space's selected cycle, each a complex number of modulus 1; ρ(W) = ∏_{a≠C} u_a(W). A colour Form's multiplier set M ⊂ U(1) is the set of colour returns its waves can carry on its cycle (C0 and C+: the whole unit circle under each reading of one trip, DERIVE-COLOUR-C6 Step 1; a Form with one value c: M = {c}). On D-JOINT with PRODUCT-RETURN, W passes with colour return m exactly when m·ρ(W) = 1. The class: every finite ι, every set 𝒲 of wholes, every M.

---

## 4. The computation

### Step 1. The general statements G-1 to G-3 (every number of spaces, every Form)

**G-1.** W passes with some m ∈ M ⟺ ∃ m ∈ M, mρ(W) = 1 ⟺ ρ(W)⁻¹ ∈ M (ρ(W) ≠ 0, as each return has modulus 1). **G-2.** With M = {c}: every W ∈ 𝒲 passes ⟺ ρ(W) = c⁻¹ for every W. **G-3.** If ρ(W₁) ≠ ρ(W₂), no c passes both (c⁻¹ would equal both). So an observation of two standing wholes with different ρ excludes every Form whose colour multiplier takes one value only; and if ρ is constant on the observed wholes, the one-valued Forms that pass are exactly c = ρ⁻¹. DERIVED (logic and the algebra of the unit circle; script check G on 2000 random families of 2 to 9 spaces and 1 to 6 wholes; Lean scratch `joint_admits_iff`, `constant_admits_all_iff`, `constant_excluded`, general in ι).

So OC-10 or OC-11 excludes such a Form exactly when the observed wholes it lists do not all have the same ρ. The rest of the computation is ρ on those wholes.

### Step 2. ρ on the observed wholes: what is on file

- **Electric.** Every observed whole has a whole charge Q in units of the proton's (OC-1; the proton +1, the neutron 0, the pions +1, 0, −1, the deuteron +1, helium-3 and helium-4 +2). On the electric whole turn (TURN-Q, which returns +1, so the three readings of one trip coincide) with Q-READ, the return is turnFactor(Q) = e^{2πiQ} = 1 (`dJoint_iff_lattice`, `electric_thirds`'s reading).
- **Spin.** The 2π turn acts on a whole's spin profiles of degree ℓ = 2J by (−1)^{2J} (SP3; `space-spin` 3.6), so it is a turn that returns σ = (−1)^{2J}, and its one-trip action on a wave of projection m along its axis is 2πm in the unit s (2m ≡ 2J mod 2 for every m of the multiplet). The three readings of one trip (DERIVE-COLOUR-C6 Step 2 (vi), written there for any turn that returns −1) give the return: **T1: e^{2πim} = (−1)^{2J}; T2 (σ inside): σe^{2πim} = (−1)^{2J}(−1)^{2J} = 1; T3 (the least closed run, 4π): e^{4πim} = 1.** For 2J even the three coincide (σ = 1).
- **Flavour, inertia, gravitational coupling, charge coupling.** No forward map on file gives their returns on an observed whole: for each, which cycle a complete wave compares is not yet understood (`Confinement.lean` lines 33 to 37: "Which comparison admits a physically complete flavour wave is not yet understood"; "The cycle and tested family are not yet understood" (inertia); "Which fixed-tide comparison and family are physical is not yet understood" (gravitational coupling); "Its receiver cycle and complete family are not yet understood" (charge coupling); `space-charge-coupling` 3.11: on the chart cycle the return e^{2πiI/s} takes every phase as the action I varies). Write ρ₀(W) for their product.

So ρ(W) = (−1)^{2J}ρ₀(W) on T1, and ρ(W) = ρ₀(W) on T2 and T3.

### Step 3. The answer under each reading

**T1, OTHERS-EQUAL (ρ₀ the same on two observed wholes of opposite parity of 2J).** ρ takes the two values −ρ₀ and +ρ₀, so by G-3 every one-valued Form is excluded. By OC-10 alone: the proton (2j = 1, OBSERVED) against the three pions (2j = 0, OBSERVED). [Fix C488-3] By OC-11 alone: the deuteron (J = 1) against helium-3 (J = 1/2). Among the 73 rows of the frozen roster table with a definite J label (T226, `roster_spin_counts`; the domain of OC-10's regularity BN-E03), 27 rows need one sign and 46 the other (rows, not distinct wholes: 33 distinct entries, 17 at integer J and 16 at half-integer J); OC-11's own census rows (the J parities by net quark number) hold both parities as well (script checks I and R; Lean scratch `parity_excludes_constant`, which needs no hypothesis on ρ₀ except that it is the same on the two wholes). With OTHERS-ONE (ρ₀ = 1 on every observed whole) the colour return each whole needs is **(−1)^{2J}**, and on every hadron with measured spin this is **(−1)^B** (OC-10's regularity; `roster_spin_parity`): [Fix C488-2] with OTHERS-ONE, the Forms that pass every observed whole are exactly those whose multiplier set contains both 1 and −1 (G-1; both parities of 2J are observed) (C0 and C+ among them, and a Form whose multiplier takes exactly the values ±1).

**T2 or T3, OTHERS-ONE.** ρ = 1 on every observed whole: G-2 gives exactly one passing one-valued Form, c = 1; the Form with no turn is it on NO-TURN-ONE; OC-10 and OC-11 both admit it. A one-valued Form with c ≠ 1 is excluded by any single observed whole (on these hypotheses OC-1 already does it).

**OTHERS-FREE (any one of the four other spaces can carry every phase on an observed whole, its reading there fixed by no observation).** For that whole, some return of that space closes the product for every colour return, so the whole passes for every colour Form: no observed whole of that kind excludes any Form. If every observed whole is of that kind, neither OC-10 nor OC-11 excludes any colour Form, whatever the reading of the spin's trip.

DERIVED in each case from G-1 to G-3 and Step 2 (script check I enumerates the eight named wholes under T1, T2, T3 with OTHERS-ONE).

---

## 5. The instances

DOMAIN.md's worked colour example (the electric half turn and a half-integer colour line both −1, the joint return +1): [Fix C488-4] the D-JOINT part of `electric_colour_joint_only` (and of `two_negative_returns`, its instance at m = 1/2) is G-1 with M the one value of the colour line's return and ρ = −1; its ¬D-SPACE conjunct comes from `product_joint_only_iff`, not from G-1. No worked example is added.

---

## 6. Exactly where this goes against established physics

- **Premise (the comparison theory; IMPORT): colour-neutral wholes are free and colour plays no part in which whole spins occur; the connection of spin and baryon number ((−1)^{2J} = (−1)^B) comes from the constituents' spins (three spin-½ shares for a baryon).** **Bridge:** where measured, the theory agrees: the observed wholes stand, with the observed J. **What the mathematics shows:** on D-JOINT with PRODUCT-RETURN, the spin's 2π turn read on T1 and the four other spaces' returns equal, the colour return of every observed whole is tied to its spin's parity: each observed whole stands exactly when its colour return is (−1)^{2J}, which by the observed regularity SP4 is (−1)^B (SP4's reason is not yet understood on file, DEF line 234; this derivation gives no reason for it), and every Form whose colour multiplier takes one value only is excluded by OC-10. On T2 or T3 the colour return plays no part in the spin's parity. The burden is on the premise that colour plays no part, which holds on D-SPACE and on D-JOINT with T2 or T3, and not on D-JOINT with T1. **Deciding observations:** a resolved number of whole units per part for a two-unit preparation through a distinguishing photon (the data named for EP-12 and X-8, not on file) for the domain; for the reading of one trip, an observation that separates T1 from T2 and T3 on any turn that returns −1 (none named on file). [Fix C488-5] SP3's observation (Werner and colleagues 1975, the sign of a spin-½ whole under a 2π turn) is on file; it gives σ = −1, which T1, T2 and T3 all take as given, so it does not separate them.

---

## 7. What is not yet understood, exactly

1. **Which reading of one trip holds on the spin's 2π turn** (T1, T2 or T3). TRIP-SIGN and TRIP-CLOSED are UNTRACED; DERIVE-COLOUR-C6 leaves the same three readings open on colour's circuit (its R2 and law list). The answer to w9 differs between T1 and the other two (Step 3).
2. **The returns of K_F, K_I, K_G and K_E on an observed whole**: which cycle of each space enters the joint return (TRIP-DOMAIN with its open item of which cycles enter, K-X.1, NOT FIXED), and whether that return is fixed on an observed whole by an observation. The answer to w9 differs between OTHERS-EQUAL, OTHERS-ONE and OTHERS-FREE (Step 3).
3. Underneath both, as before: which of D-SPACE and D-JOINT is physical (EP-12), and PRODUCT-RETURN as physics.

Nothing is offered to close any of them. Catalog and archive searches: section 1.

---

## 8. The Lean obligation: a card only for what the computation shows (`proof_cards\R488_COLOUR-OC-COMPUTE.md`)

General in the number of spaces (any finite ι), in the wholes and in the Form's multiplier set; in ROOT-L beside `CollapseFromObservation\DomainReadings.lean` (where `DJoint` lives; a file beside `Patterns\Analysis\Colour.lean` importing it serves as well):

1. `joint_admits_iff` (G-1): `restReturn C u ≠ 0 → ((∃ m ∈ M, DJoint (∏ a, update u C m a)) ↔ (restReturn C u)⁻¹ ∈ M)`.
2. `constant_admits_all_iff` (G-2): `c ≠ 0 → ((∀ w, DJoint (∏ a, update (u w) C c a)) ↔ ∀ w, restReturn C (u w) = c⁻¹)`.
3. `constant_excluded` (G-3): `restReturn C (u w₁) ≠ restReturn C (u w₂) → ¬ (DJoint … w₁ ∧ DJoint … w₂)` for every c.
4. `parity_excludes_constant` (the T1 instance with OTHERS-EQUAL): spin returns −1 and +1 on two wholes, every other non-colour return equal on both: no one-valued Form passes both.
5. `unit_rest_admits_one` (the T2/T3 instance with OTHERS-ONE): `(∀ w, restReturn C (u w) = 1) → ∀ w, DJoint (∏ a, update (u w) C 1 a)`, and c ≠ 1 fails every whole.

Items 1 to 5 compiled in scratch with `lake env lean` (axioms `propext`, `Classical.choice`, `Quot.sound`). Mathlib: `Finset.mul_prod_erase`, `Finset.prod_congr`, `Function.update_self`, `Function.update_of_ne`, `eq_inv_of_mul_eq_one_left`, `eq_inv_of_mul_eq_one_right`, `inv_mul_cancel₀`, `mul_inv_cancel₀`, `linear_combination`. Chance: **LIKELY**. What the card does not carry, because the computation does not give it: a statement that OC-10 or OC-11 excludes such a Form without the hypotheses T1 and OTHERS-EQUAL; those are carried as hypotheses, never as settled.

---

## 9. Checks run, and precision

`scripts\colour_oc_compute.py` (exact: returns as rational exponents mod 1), output `scripts\colour_oc_compute_output.txt`: G (G-1 to G-3 on 2000 random families), I (the eight named wholes under T1, T2, T3 with OTHERS-ONE; the needed colour returns; (−1)^{2J} = (−1)^B on them), R (the roster's 73 rows: 27 and 46). ALL CHECKS PASS. Every value is exact (whole and half spins, whole charges, roots of unity); no measured value with an uncertainty enters.

---

## 10. The proof gate, G1 to G10

- G1 Claim: `space-colour` C5 (the selector on D-JOINT for every Form, not only those whose factor takes every phase); `unify-strong` 2.3 (register R488).
- G2 Not already proved: `product_joint_only_iff`, `phase_joint_only_iff` classify the joint-only passes and do not quantify over a Form's multiplier set; `electric_colour_joint_only` is one case of G-1 (catalog, section 1).
- G3 General: every finite set of spaces, every set of wholes, every multiplier set; the observed wholes enter as the instance. GENERAL.
- G4 No special place: none.
- G5 Not one objection: it answers DERIVE-COLOUR-C6's w9 for every Form at once (G-1).
- G6 Not weaker: DERIVE-COLOUR-C6's Step 1 for the all-phase Forms is G-1 with M = U(1); nothing is dropped.
- G7 Needed: without it, C5 on D-JOINT stops at "not computed".
- G8 Reported: N = 1 (the card's three general statements, with two instances), S = 0, W = 0, T = 0.
- G9 Physics proof: this file.
- G10 Reviewed: the check (T2) gets G1 to G9.

---

## 11. Objections, with the place that answers each

1. *"OC-10 excludes a one-valued colour Form."* Only on T1 with the four other returns equal on the compared wholes: Step 3; otherwise not.
2. *"Spin and colour are separate, so the spins cannot bear on colour."* On D-JOINT with PRODUCT-RETURN the product joins the returns (it does not join the spaces); Step 1.
3. *"The four other spaces return 1 on every whole."* A hypothesis (OTHERS-ONE), not on file: Step 2, section 7.
4. [Fix §5] *"The roster rows decide the exclusion."* One pair of observed wholes suffices (G-3); the rows are not needed (C488-3).
5. [Fix §5] *"SP3 (Werner 1975) decides the trip reading."* It gives σ = −1, which T1, T2 and T3 all take as given (C488-5).

---

## 12. Corrections applied

FIX-HOLD-P, Sunday 6 December 2026, from 21:30 PST (by `date`). Source: `TR\reviews\CHECK-HOLD-P.md`, its corrections C488-1 to C488-6 (its 1.10), its unfounded objections for R488 (its section 5, "added by this check to each derivation's section 11") and its re-gate (its 1.11 and 8). The check finds no statement that does not agree, and lists no narrowing for R488 (its section 6 lists C524-3, C524-4, C526-2, C723-1, C723-3 only). Each change stands where the check places it, in the check's words, marked [Fix C488-n]; the two objections are marked [Fix §5]. Copies before the fix, beside each file: `DERIVE-COLOUR-OC-COMPUTE.before_fix.md` (sha256 `5612de70…60e8`), `TR\proof_cards\R488_COLOUR-OC-COMPUTE.before_fix.md` (`f28f520f…d903`); the card after the fix: `69e80c80…4615`. Two widenings (C488-2, C488-6, the check's section 6); the rest correct without weakening.

- **[Fix C488-1]** §2, the premise table, row "The one-trip readings …", the label column: T1's label in the check's words; "TRIP-SIGN, TRIP-CLOSED UNTRACED" kept after it.
- **[Fix C488-2] (a strengthening)** §4 Step 3, the T1 paragraph: the old words stood as the check quotes them and are replaced by its new words; the parenthesis that followed them ("C0 and C+ among them, and a Form whose multiplier takes exactly the values ±1") is kept. §0 item 3, the first bullet: the same content stood there in other words ("a Form whose multiplier takes both values ±1 passes, and so does every Form whose multiplier takes every phase (C0, C+)"); replaced by the check's new words, with the old clause's last part kept as "every Form whose multiplier takes every phase (C0, C+) is among them". Carried by: G-1 (Step 1) with both parities of 2J observed; the check's script lines G-1, I and C.
- **[Fix C488-3]** §0 item 3, the first bullet (the old words stood as the check quotes them), and §4 Step 3, where they stood as "among the roster's measured-spin rows, the 27 at J = 0 or 1 against the 46 at J = 1/2 or 3/2": both replaced by the check's sentence; in Step 3 the script and Lean pointers after it are kept. Carried by: the check's script lines R ("distinct entries with a definite label: 33 (17 integer J, 16 half-integer J)") and C (the census rows with J label OBSERVED: 56 at integer J, 24 at half-integer J). Not load bearing (G-3 needs one pair).
- **[Fix C488-4]** §5: in the check's words; DOMAIN.md's description of its example (the electric half turn and a half-integer colour line both −1, the joint return +1) kept before them.
- **[Fix C488-5]** §6, "Deciding observations": the check's sentence on SP3, added after "(none named on file)".
- **[Fix C488-6] (a widening, in the card)** The card's Output: 3a `one_space_differs_excluded` (GENERAL) added; 4 `parity_excludes_constant` and 5 `unit_rest_admits_one` stated as its instances, each in the checker's compiled text (`LEAN\patterns_codex2\check_hold_p\CheckR488.lean`); pseudo code steps 6 and 7 rewritten in the check's words, step 6's proof steps read from the checker's proof. The card's gate line: "re-gate: GO (CHECK-HOLD-P)".
- **[Fix §5]** §11: objections 4 and 5, in the words of the check's section 5.

**Physics item 9, in so many words.** Nothing is narrowed in this file: the check lists no narrowing for R488, and none is added here. C488-1 changes a label (T1's selection is as open as T2's and T3's, which §7 item 1 already said); C488-3 changes an attribution and the words "rows" against "wholes" (not load bearing); C488-4 and C488-5 add what an instance and an observation carry. The premise of general relativity a narrower wording would assume: none (the check, 1.6: no premise of general relativity is touched).

**Left as written** (a sentence that states a corrected result at a place the check does not name; listed, not changed):
- C488-2: the card's Test case ("the Forms whose multiplier takes ±1 (C0, C+, a two-valued Form) pass", without "exactly").
- C488-3: §2's premise row "The roster's measured-spin rows: … | OBSERVED through the census"; the card's inputs ("OC-11 (…; the roster's 73 rows)"). Each attributes the 73 rows to OC-11's census.
- C488-4: the card's pseudo code step 8 ("`electric_colour_joint_only` and `two_negative_returns` (DomainWaves.lean) are (1) with ρ = −1"); §10 G2 ("`electric_colour_joint_only` is one case of G-1").
- C488-6: §8, the derivation's own list of the card's statements (no `one_space_differs_excluded`; "Items 1 to 5 compiled in scratch"); §10 G8 ("N = 1 (the card's three general statements, with two instances)"); the card's Name line ("five statements: … GENERAL; … their instances"); the card's Mathlib line (step 6 now uses `mul_eq_zero`, not named there).
- Out of date, not named: the state line's "NEXT: the independent check (T2)" as first written is replaced by the new state line; §9, which describes the script as first run (this section gives the run after the fix).

**Candidates for the next check** (a change that seems to follow from a correction; none applied):
1. From C488-3: the attribution of the 73 rows in §2's premise row and in the card's inputs.
2. From C488-6: the number of general statements in §8, §10 G8 and the card's Name line; `mul_eq_zero` in the card's Mathlib line.
3. From C488-4: the card's pseudo code step 8, where `electric_colour_joint_only` is called an instance of (1) as a whole.
4. From C488-2: "exactly" in the card's Test case.

**Not corrections, not carried in:** the check's 1.9 (what is not yet understood, confirmed as §7 states it) and its catalog lines; its section 7 (for the author: none).

**The scripts, re-run.** `python -I -B -X utf8 scripts\colour_oc_compute.py` (21:35 PST): exit 0, ALL CHECKS PASS, its output byte-identical to the stored `scripts\colour_oc_compute_output.txt` (sha256 `70b6188e…c5e0`; script `a3f447ba…870c`, unchanged; a copy of this run's output in `TR\reviews\FIX-HOLD-P_work\colour_oc_compute_rerun_output.txt`). No line was added to it: every correction above changes words, a label, an attribution or the card, and each computed value it names is a line of the check's script. The check's `TR\reviews\CHECK-HOLD-P_work\r488_check.py`, run again (21:36 to 21:39 PST): exit 0, ALL CHECKS PASS, its output byte-identical to `r488_check_output.txt` (`82f56310…5bc8`), stored as `TR\reviews\FIX-HOLD-P_work\r488_check_rerun_output.txt`. The card's statements compiled again (21:31 PST): `LEAN\patterns_codex2\fix_hold_p\FixR488.lean` (the checker's file, only its namespace and its header comment changed), `lake env lean` from `LEAN\patterns`: six theorems, each on `propext`, `Classical.choice`, `Quot.sound` only; no `sorry`; no warning (output `FixR488_compile_output.txt` beside it). `GR\project\tools\check_words.py` after the fixes: see the state line.
