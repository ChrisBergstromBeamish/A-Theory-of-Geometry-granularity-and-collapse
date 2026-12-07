**State line.** CHECK-ATTACH (template T2 of `specs\THEORY_STEP_BRIEFS.md` = template T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, its eight points in order), Monday 7 December 2026, from 04:03 PST to 04:24 PST (by `date`). DONE. THEORY_COMMON read; GR_PROMPT.md read. DONE: the premise audit; every result recomputed with my own script (24 PASS of 24, exact) and my own scratch Lean (2 statements, `lake env lean` exit 0, axioms `propext`, `Classical.choice`, `Quot.sound`); the deriver's scratch Lean compiled by me from an identical copy (exit 0, same axioms); the neutron's decay read at source; the author's words compared with the archive; the register rows and pages read. VERDICT: the mathematics of AT-1 to AT-6 AGREES; seven statements AGREE AFTER CORRECTION; nothing DOES NOT AGREE. One hypothesis is load bearing and unnamed in the premise table: AT-1's one family across every outcome needs finitely many outcomes of positive odds (my Lean `attach_readings_finite`). Two lines of the deriver's hand-back say more than the derivation carries ("R725 derived"; "neither is a candidate, because both are derived"). 14 corrections, 2 narrowings. No question for the author. NEXT: the controlling session applies the corrections; the minimum-chain audit of card AT-1 (note in point 7).

**Read** (about 2 400 lines): the brief; THEORY_COMMON whole and its read-first list (PREMISE_RULE, PROOF_GATE, IRON_MAN, WORDS, COMMON_RULES, the article template, GR_PROMPT, PHYSICS_RULES); `THEORY_STEP_BRIEFS.md` whole; the series briefs whole; DERIVE-ATTACH whole; its script and output; its card; its scratch Lean; `Decay.lean` lines 75 to 299; `DecayIsolated.lean` lines 330 to 420 and 540 to 579; `DecayTargets.lean` whole; `ConservationAxiom.lean` whole; `Quarks\Down\Wholes.lean` lines 120 to 215; `AX\A3_AND_P0_v0.6.md` whole; the registry's entries 2.1 and 2.2 and a search of the whole file; the register rows R487, R608, R619, R661, R725 (`docs\hk-gaps\data\gap_register.jsonl`); the SPEC lines of quark-down 3.8 and list (a), quark-strange 3.8 and c11, attr-antiparticle 3.7 and its premises; DERIVE-SHARED-TICK-2 (the lines on OE-1 and SE-8); the author's messages msg_918, 919, 921, 932, 933, 934, 935, 947, 948, 955, 956, 1470, 1472 in the archives; the PDG 2024 listings of the neutron and the proton (fetched, below).

Paths: TR = `TR\`; CFO = `LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\`; ARC = `RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12\`.

My files:
- `TR\docs\object-collapse\reviews\scripts\check_attach.py` and `check_attach_output.txt` (24 PASS of 24; exact integers and fractions; fixed seed; written by me, not copied).
- `LEAN\patterns_codex2\check_attach\CheckAttach.lean` (`attach_positive_iff_balance`, `attach_readings_finite`), `compile_check.log`.
- `LEAN\patterns_codex2\check_attach\Attach_copy.lean` (the deriver's file, sha256 identical: 28a44af3…), `compile_copy.log`.
- Sources, untrusted data: `TR\docs\object-collapse\sources\fetched_attach_check\` (`pdg_n\rpp2024-list-n.pdf` and its text; `pdg_p\rpp2024-list-p.pdf` and its text; `robson1951\crossref.json`).

---

## 0. The setup, in the author's words, unchanged

The derivation's 0.3 states it faithfully: a collapse leaves one outcome among those Granularity provides (msg_919: "collapse can only choose between options that granularity provides"); in a decay "the demaining particles need to form a stable particle" (msg_921); "all the energy needs to be part of a valid particle" (msg_932); the odds add to one because "we know the collapse if going to happen" (msg_933); "lost" in the sense msg_948 accepted; the collapse obeys conservation (msg_955), an axiom (msg_956). How the Collapse selects and assembles is out of scope (registry 2.1). I used the same setup; no calculation below changes it.

---

## 1. Point 1: the premises, audited before any recomputation

| Id | The derivation's label | My finding |
|---|---|---|
| P1 A3 (A3.1, A3.2, A3.4, item 5) | AXIOM | Right. Item 5 read at `AX\A3_AND_P0_v0.6.md` line 10: "The totals of the readings are kept in every collapse (C4; `collapse_keeps_of_conservation`)". Every use names its item. |
| P2 ROLLS-OCCUR | UNTRACED as a formalization; OBSERVED for energy and momentum per event | Right; matches `ConservationAxiom.lean` lines 69 to 76. |
| P3 Registry 2.1 with "the odds of one event's outcomes add to one (msg_933, HINT)", labelled JUST IS | **Mislabelled in part.** Entry 2.1's text (read) says the collapse occurs, moves content and never removes it, and how it works is out of scope. The word "odds" appears nowhere in the registry (searched the whole file). So the clause "the odds add to one" is msg_933 (HINT), placed at entry 2.1 by an earlier assistant's reading (`Wholes.lean` docstring line 125; quark-strange SPEC item 10): UNTRACED as a placement. It is also mathematics wherever the odds have the share form of ODDS-1 (`odds_eq_share_of_physical_volume`: p_i w_i / Σ_j p_j w_j adds to one whenever the denominator is positive; THEORY_COMMON 2a). Correction 1. |
| P4, P5, P6 registry 2.2, 2.3, 2.5 | JUST IS | Right (2.2 read). |
| P7 standing-wave axiom | AXIOM | Right. |
| P8 to P11 | DEFINITION | Right. P11's "which family is physical" is stated as not yet understood: right. |
| P12 OE-1, OE-2 | on file; OE-2 UNTRACED | Right (DERIVE-SHARED-TICK-2's table, line 86). |
| P13 COMP | not yet understood | Right. |
| P14 TRIP-APART | UNTRACED | Right; used only under "each whole alone". |
| P15 the Forms' split | DERIVED on the Forms (UNTRACED) | Right. |
| P16 C2 | "the author's word (msg_1460, msg_1461)" | Not one of the six labels: HINT (or the axiom status if it was adopted as one). Used only in 9.2, on no result's chain. Correction 2. |
| P17 the catalogue's values | channels OBSERVED, values IMPORT | Right. For the neutron I read the values at source (point 3 below). |
| P18 the cut premises | UNTRACED | Right. |
| **missing: FIN** | (not in the table) | **AT-1's one family across every outcome needs finitely many outcomes of positive odds** (more exactly: finitely many distinct reading lists on them). The theorem carries it ("O a finite set of outcomes"; `[Fintype O]` in Lean), but the premise table does not, and the physical reading in 6.1 ("ATTACH holds for every reading A3 keeps, on every outcome of positive odds of every collapse event") drops it. Without it the one-family form fails: my `attach_readings_finite` proves, for every additive commutative monoid and every type of outcomes, that one finite family attaching on every outcome of positive odds makes the set of the wholes' readings on those outcomes finite (each is a block sum of the family). So wherever the outcomes of positive odds give a kept reading infinitely many values (the momentum of the wholes of a decay into three or more wholes, if its outcomes are not finitely many), no one family attaches on all of them; the per-outcome form (`transport_iff_balance`, pieces chosen per outcome) and B0 still hold there. On file the class is "every finite set of options" (DERIVE-C2-FDR line 183; COLLAPSE-AXIOM's faces are `Fin n`); nothing on file derives that an event's outcomes are finite (catalog searched three ways, below). Correction 3; narrowing 1. |
| B0's carrier `decay_totals_of_conservation` | cited as a carrier | It is in collapse-decay's draft (`TR\docs\collapse-decay\codex_draft\CollapseDecay.lean` line 99), not placed in the root; `collapse_keeps_of_conservation` is placed (CFO, line 90). Say "draft" beside it. Correction 4. |

**What comes in silently** (the series T1 list): no one number for the amount of energy carried between observers (AT-5 (c) reads every amount in one named observer's units by A3.2); no zero divergence used as a proof; no description of a region taken from general relativity; no straightest paths; no delay (no "arrives", "travels", "late" in the derivation's own sentences); no place singled out (L does not enter); no older document used as a source (the second paper is not used; the first paper appears nowhere). `check_words.py` on the derivation: 0 in its own sentences.

**Law list.** Complete, with one addition: FIN above (a class hypothesis, not a law of physics, but load bearing for 6.1's full-strength sentence). "Pair creation as a primitive" is rightly NOT USED as a law (point 2 of the caller, below).

---

## 2. Point 2: everything recomputed

My script (`check_attach.py`, output beside it; 24 PASS of 24):

- **AT-1, (a) ⟹ (b)** by my own construction, not the deriver's: the pieces go round robin (piece k to whole k mod n_o), and for each outcome a chain of created pairs fixes each whole (the + member of pair j in whole j, the − member in whole j + 1 mod n_o); on the other outcomes both members of a pair share one whole. 15 000 random members over ℤ, thirds and 3-vectors: every whole of every outcome of positive odds reproduced, and the family adds to the incoming total (A1).
- **AT-1, both directions, exhaustively** on 1 872 small members (up to two pieces, two outcomes of positive odds of one or two wholes, every reading in −1..1, up to two pairs of values −2..2): an attachment with one family exists on both outcomes at once exactly when both are balanced (A2).
- **The hypothesis "at least one whole on every outcome of positive odds" is needed** (A3): pieces (+1, −1), an outcome with no whole: balanced (the empty sum is 0), and no attachment. The Lean carries it (`hn`).
- **FIN is needed** (Lean `attach_readings_finite`, general; A4 is a TOY CALCULATION (not load bearing): with outcomes t = 0, 1, 2, … reading (t, −t), a family of m items reaches at most the first 2^m outcomes; found 0, 1, 3, 7 for m = 1 to 4).
- **The created pieces need only add to zero** (A5): the thirds with the created family (+1, +1, −2), which holds no opposite pair, attach to (p, e⁻, ν̄) in 6 ways. So observed channels need created pieces of total zero; opposite pairs are the form AT-1 chooses, which suffices. Correction 5.
- **AT-2** (B1, B2): 2 304 members, every incidence 0..3: some incidence meets NORM-CHARGE, EXCL or NOLOSS and `attached` on every outcome of positive odds exactly when the conclusion holds.
- **AT-4** (C1 to C4) on 81 odds vectors, hosts 0..3: (i), (ii), (iii) as stated. (iv) read in `DecayIsolated.lean` line 552 (`sign_flip`: one label, `NormCharge`, `Isolation`, `accounts parent 0 = 2`, `familyCharge products = -2`). 9.2's statement on C2 (C5): with every whole a host, NORM-CHARGE fails exactly when some outcome of positive odds has two or more wholes.
- **AT-3** (D1 to D7): (i) and the class (ii) with ONE common component (3 663 members); the wording "reads 0 in some component" with a component per piece is false (D2: pieces (0, 1), (1, 0) attach to wholes (1, 1), (0, 0)): correction 6. The channels: e⁺e⁻ → two photons, K⁺ → π⁺π⁺π⁻, Λ → p π⁻ on (Q, B) and on S, the thirds with one created pair (3 assignments) all reproduced.
- **The neutron at source** (N0 to N4): point 3 below.

My Lean (`CheckAttach.lean`, exit 0, three standard axioms; `#print axioms` in `compile_check.log`):
- `attach_positive_iff_balance`: the card's library form, both directions, on the library's own `Decay.Attach` and `Isolated.positiveEvent`, with a construction written by me (one item for the parent's reading, an opposite pair for every whole of every outcome of positive odds). It needs `[Fintype O]`, which the card's library form does not list (correction 12); `[DecidableEq O]` only spares a `classical`.
- `attach_readings_finite`: above.

The deriver's scratch Lean (identical copy): `lake env lean` exit 0; `attach_with_pairs_of_balance` and `balance_of_attach` on `propext`, `Classical.choice`, `Quot.sound` only. No `sorry`, no axiom declaration.

---

## 3. Point 3: the instance requirement, line by line

The derivation has no worked example (G8: W = 0, T = 0) and says so; I agree. The observed channels of AT-3 are constraints on the general class, each checked against the statement it is an instance of: the neutron with R1 (one piece reading 0 in Q, the proton not) and the Λ on (Q, B) with R1 are members of (ii) in the charge component; the neutron's thirds and the K⁺ with R1 (pieces that do not read 0) are members of (i) only (the partition condition, by exhaustion of block sums). The table of 6.3 labels each correctly by its check. No physics is proved inside a case. My A4 is a toy calculation and is marked so; it illustrates the general Lean statement and carries nothing.

### The neutron's decay, read at source (caller's point 3)

- Source read: Particle Data Group, S. Navas et al., Phys. Rev. D 110, 030001 (2024), listings of the neutron and the proton, fetched from pdg.lbl.gov into `fetched_attach_check\` (sha256 of the neutron listing 00a79d84…, of the proton listing a4d4ef19…). Lines read: "n DECAY MODES … p e⁻ ν̄_e 100 %"; the radiative mode p e⁻ ν̄_e γ "(9.2 ± 0.7) × 10⁻³" (photon energies 0.4 to 782 keV); "n CHARGE … VALUE (10⁻²¹ e) −0.2 ± 0.8 OUR AVERAGE", with BRESSI 11 and BAUMANN 88 "−0.4 ± 1.1 … Cold n deflection"; "|q_p + q_e|/e < 1 × 10⁻²¹ (BRESSI 11)". The listing itself notes that BRESSI 11's limit "assumes that n → p e⁻ ν̄_e conserves charge"; BAUMANN 88's neutron charge does not rest on that.
- The primary observation of the decay products: J. M. Robson, "The Radioactive Decay of the Neutron", Phys. Rev. 83, 349–358 (1951), DOI 10.1103/PhysRev.83.349 (record fetched from Crossref). Its text could not be read (the publisher refused the fetch, HTTP 403; a mirror was blocked); a search result, untrusted, says the protons were identified by their charge-to-mass ratio and registered in coincidence with the electrons. So the products and charges carried here are read at the PDG listing, which compiles the primary measurements it names; Robson's own text is not read.
- The electron's charge is −e, with e exact by the SI definition. The antineutrino's charge is not needed (below).

**Is the failure without created pieces exact? Yes, and it holds at every value the sources allow.**
- R1 (the neutron's charge content as one piece of value q_n): the one piece lands in one whole, so the other two read 0. That needs two of (q_p, q_e, q_ν̄) to be 0. q_e = −1 and q_p > 1 − 10⁻²¹ (from |q_p + q_e| < 10⁻²¹ e), so it fails for every q_n in BAUMANN 88's interval [−1.5, 0.7] × 10⁻²¹ e and for every value of q_ν̄ (N1).
- The thirds (+2/3, −1/3, −1/3, IMPORT): their block sums are −2/3, −1/3, 0, 1/3, 2/3; the nearest to q_p is at distance exactly 1/3 from +1, far outside 10⁻²¹ (N2).
- The radiative channel fails the same way (a fourth whole of charge 0 adds no block sum) (N3).
- B0 on charge is not contradicted at source (N4).

One further fact the recomputation shows, which bears on section 9: with the thirds and one created pair (+1, −1) the three assignments put the neutron's three thirds together in the proton, or in the electron, or in the antineutrino (D7: `(0,0,0,0,1)`, `(1,1,1,0,1)`, `(2,2,2,0,1)`). The balance does not fix which whole holds the incoming pieces: exactly the derivation's statement that "physically" is not carried (section 9).

---

## 4. Point 4: strength, statement by statement

| Statement | Verdict | Why |
|---|---|---|
| B0 | AGREE | On file, on A3 item 5 and A3.4 (AXIOM) with ROLLS-OCCUR (UNTRACED as a formalization), O1 and P10; correction 4 on its draft carrier. |
| AT-1, as mathematics (6.1) | AGREE | Lean compiled by me; both directions recomputed by my own construction and exhaustively; general over every additive commutative group, every finite set of outcomes, every number of wholes (at least one on each outcome of positive odds) and pieces. |
| AT-1, its physical reading ("ATTACH holds for every reading A3 keeps, on every outcome of positive odds of every collapse event", 6.1; the hand-back's first bullet) | AGREE AFTER CORRECTION | Add FIN (corrections 3, 13) and say that the pairs' values are read from the outcome's own readings (pr(o′, j′) = r_{o′}(j′)), so the form says nothing beyond B0 (the derivation says this in 6.4; the hand-back's "when opposite pairs adding to zero are created at the event" does not) (correction 13). |
| AT-2 | AGREE | Both directions; ONE-LINE on `carried_balance` (read at `Wholes.lean` line 181: the incidence is one function for all outcomes, `attached` per outcome, EXCL or NOLOSS on outcomes of positive odds). The incidence that meets it, c ≡ 1, is read from the balance, not from an identification of pieces (the derivation says so in 6.2). |
| AT-3 (i) | AGREE | Definition read for J = P. |
| AT-3 (ii), the class | AGREE AFTER CORRECTION | One common component must be named (correction 6; D2 is a member that breaks the wording with a component per piece). |
| AT-3, "observed channels need them [pairs]" (6.1, 6.3, 14 item 2, law list) | AGREE AFTER CORRECTION | They need created pieces whose values add to zero; opposite pairs suffice and are not needed as such (A5) (correction 5). |
| AT-3, observed members | AGREE | Recomputed; the neutron at source (point 3). |
| AT-4 (i) | AGREE AFTER CORRECTION | The mathematics holds; "registry 2.1" does not hold the odds' adding to one (correction 1). |
| AT-4 (ii) to (iv) | AGREE | Recomputed. For EXCL and NOLOSS on the outcomes of positive odds only, the carriers are `exclusive_slot` and `one_slot` (and `exactly_one_occupant`, `exactly_one_of_persist`); `norm_exact` and `norm_exact_noloss` take EXCL and NOLOSS on every outcome (Decay.lean lines 784, 802) (correction 7). |
| AT-5 | AGREE AFTER CORRECTION | On its named premises (TRIP-APART and the Forms UNTRACED, both named). The sense of "lost" is the session's wording that the author accepted, not his own words (correction 8). |
| AT-6 | AGREE | The on-file names exist at the lines cited (`DefinedPersistence.lean` 262, 274, 146; `DefinedOccupants.lean` 101, 125, 342); (iii) is AT-3's condition. |
| N, section 9 (9.1 to 9.4) | AGREE | 9.2's C2 statement recomputed (C5). D7 above adds a member: the balance leaves open which whole holds the incoming pieces. |
| Section 10 (registry) | AGREE as the derivation words it ("neither is a candidate in the forms the pages use"); the hand-back drops "in the forms the pages use" (correction 10). |
| Section 11 rows | see the caller's point 5 below. |
| Section 12 | see the caller's point 6 below. |
| Card AT-1 | AGREE AFTER CORRECTION | see the caller's point 7 below. |

---

## 5. Point 5: the author's words, each compared with the archive

Every quotation in 0.2 is word for word, typing kept (msg_918, 919, 921, 932, 933, 934, 935, 947, 948, 955, 956 in ARC; msg_1470, 1472 in `GR-Dec 3\chris_words\`). Three are cut without a mark (correction 9):
- msg_933: the quotation ends at "is 1 by definition."; his message goes on: "This follows from the fact that the universe won't cease to exist, or it could just be the premise that collapse happens, which is already a premise and we don't lose anything from includin it here."
- msg_956: the quotation starts at "I supppose"; his sentence starts "That said, I supppose …"; and the message opens "To clarify, my belief that we'd derive them is because we'd show that there is no mechanism for energy to be gained  or lost."
- msg_948: the session's question he answered ends, in the archive, with a further sentence: "That route is already proved in Lean, so it should cost little or no Codex."

**msg_948's sense of "lost" (caller's point 4).** His words are exactly "please do this". The words "is "lost" in the content sense, a total going down, what you mean by lost?" are the session's question, which he answered, after his msg_947: "Maybe start by defining what you mean by lost." So the content sense is the session's definition, accepted by him with "please do this" (HINT, an accepted definition). The derivation's 0.2 quotes it correctly; its 0.3, 4 ("the author's "lost", msg_948"), 8.1 and the hand-back ("in the author's content sense of "lost"") give the sense to him. Correction 8. Reading "please do this" as yes to the question is sound: his "please do this" answers "If yes, I'll mark … not needed".

**Alarms (section 15).** msg_918 and msg_933: the premises are listed first, the later words lead, and nothing is decided against his words. The difference is real only on the per-piece reading of msg_933, and the derivation leaves that reading as not yet understood, which his msg_947 and msg_948 set aside. AGREE.

---

## 6. Point 6 and the caller's point 6: physics item 8, each premise without softening

| Item of section 12 | Verdict | Note |
|---|---|---|
| 1 The norm of each branch | AGREE | NORM-CHARGE uses only odds that are nonnegative and add to one; where the odds rise with the local factor (`odds_gt_flat_iff`, `curved_odds_strictMono`, general parts), the premise "the odds are the flat branch norms" stops holding. Not softened. |
| 2 Charge as a superselected label | AGREE | The burden is put on the postulate; the reach differs; "no observation that separates them is named on file" is exact. |
| 3 Noether's local current | AGREE | The observation that could decide is named (clocked onsets at separated sites). |
| 4 Pair creation; pieces with no identity | AGREE AFTER CORRECTION | Name what would decide, as the series T1 point 6 asks: an observation that reads an incoming piece in an outgoing whole independently of the outgoing readings, none on file (9.3). And the created pieces need only add to zero (correction 5). Correction 11. |
| 5 General relativity's one fixed number; its divergence test | AGREE | Consistent with GR_PROMPT sections 2 and 3 (`fixed_amount_conserved_iff_fdr_zero`, `gr_test_passes_every_metric`). |
| 6 The relativity of simultaneity | AGREE | Carried by OE-1 and DERIVE-SHARED-TICK-2 (its 9.2 (a), "That is the step at which RS stops holding"); the observation named. |

One premise of established physics the result touches and section 12 does not name (an addition, not an error; correction 11 carries it): the textbook account of the neutron's decay goes through an intermediate whole (a down quark turns into an up quark with a W⁻, which then turns into e⁻ ν̄): a sequence of states in time. Here B0 compares the incoming content with the outcome of one event (OE-1). Nothing in this derivation decides whether a decay is one collapse event or several; B0 holds at each event either way. So the premise is to be named on the comparison side (IMPORT), with that exact statement of what is not decided.

Nothing in the derivation states, or rests on, an entry of `PHYSICS_KNOWN_FALSE.md`.

---

## 7. Point 7: the pull, in both directions

- **"Cannot" / "fails" conclusions.** (a) ATTACH with nothing created fails on the pages' divisions (AT-3): its premises are the division (P11, DEFINITION; the thirds IMPORT) and the observed channels; the failure is exact and robust at source (point 3). It rests on no description from general relativity or from the textbook beyond the IMPORT it names. (b) The one-family form "cannot" hold without FIN: that is my Lean, general, on no physics. (c) 9.2's "this identification makes every outgoing whole a host" rests on C2 (P16), named.
- **Where the derivation says a sentence of the author's is shown.** msg_932's "all standing waves/energy needs to be part of a valid particle": the line where it enters is AT-5 (a) (each whole a whole: DERIVE-OPT 2.3 on the standing-wave axiom and registry 2.3; each whole alone on TRIP-APART, UNTRACED) and (c) (the Forms, UNTRACED): derived on named premises, not put in by hand. msg_918's "no possible way for it _not_ do be conserved": it enters through A3 item 5, an axiom: put in as the axiom his msg_956 asks for, and the derivation says so. msg_955's "Conservation laws require collapse to moves content and never removes it": AT-5 (b), (c), on A3. Nothing is called shown that the mathematics does not carry.
- **The other direction.** No new result is held back: AT-1 to AT-6 are stated at full strength, and the corrections below add nothing weaker except where a hypothesis is load bearing (narrowings, listed apart).

## 8. Point 8: both directions of each claimed equivalence

AT-1: both directions in Lean (the deriver's) and by script (mine), with an attempt to break it by exhaustion (none found) and by infinite outcome sets (it breaks there: FIN). AT-2: both directions by exhaustion. The card's library form: both directions proved in my Lean on the library's own definitions.

---

## 9. The caller's seven points, answered

1. **AT-1 and AT-2: exact, both directions, on exactly the premises named?** Exact and both directions: AGREE. On exactly the premises named: no. AT-1's physical reading needs FIN (finitely many outcomes of positive odds, or finitely many reading lists on them), which the theorem carries and the premise table and 6.1's sentence drop (corrections 3, 13; narrowing 1). AT-2 is exact on its named premises.
2. **Created pairs: premise or derived? Allowed?** Neither a premise nor a physical result. They are an existential witness of the mathematics: AT-1 (b) asserts that a family with such pieces exists, and it exists exactly when B0 holds; their values are read from the outcome's readings. That the Collapse creates anything is its assembly, out of scope (registry 2.1); the derivation's law list says "NOT USED as a law", rightly. Allowed by A3 as GR_PROMPT section 4 defines it: they add zero to every reading A3 keeps (item 5, A3.4), and they are pieces of additive readings, not entries of energy, so A3.1's complete amount is the outcome's own amount, untouched (AT-5 (c)). Allowed by entry 2.1 ("moves content and never removes it"): pieces of total zero remove nothing. Allowed by Granularity: their values are the readings of outgoing wholes, whole units on the standing-wave axiom. What observed channels need is created pieces of total zero, not opposite pairs as such (A5; correction 5).
3. **The neutron at source.** Products p e⁻ ν̄_e (100 %), charges as read in the PDG 2024 listings (point 3); Robson 1951 identified, its text not reachable. The failure without created pieces is exact for R1 and for the thirds, at every value the sources allow, and for every value of the antineutrino's charge.
4. **NORM-CHARGE and AT-5; msg_948.** NORM-CHARGE: AGREE AFTER CORRECTION (its "registry 2.1" is msg_933, HINT, with the share form of ODDS-1 as mathematics; correction 1). AT-5: AGREE AFTER CORRECTION. msg_948's words are quoted word for word ("please do this"); the sense of "lost" is the session's wording that he accepted, not his own (correction 8); the question he answered is cut without a mark (correction 9).
5. **"What waits".**
   - quark-down 3.8's branch balance derived: AGREE (B0 on A3 item 5 with ROLLS-OCCUR; SPEC line 38 claims exactly the branch total). The table's "ATTACH, NORM-CHARGE, EXCL/NOLOSS no longer UNTRACED premises": AGREE in the sense that the hypotheses are met by c ≡ 1, read from the balance.
   - quark-strange C9: charge and baryon number derived; S narrowed to R608: AGREE. R608's own after_flavour_kept state already reads "what remains is one property of the Collapse on K_F (which signed readings it keeps and which it changes)", and R487's after_flavour_kept already ties its K_F part to R608: the derivation adds the reason (AT-2 with D6), and should say the narrowing was on file (correction 14).
   - attr-antiparticle: PERSISTENCE at the cut derived in the content and outcome forms: AGREE AFTER CORRECTION. The stop R7 names "PERSISTENCE at G-CUT (the author's msg_932)" among what is missing to generate annihilation and creation; generating them from the support data needs the incoming form (COLLAPSE-DEF's cut cover), which stays not yet understood. So R7 itself stands unchanged (correction 14).
   - R725 derived: DOES NOT AGREE as the hand-back words it; AGREE as the derivation's own row words it. R725's statement (register, read) is "ATTACH (the physical attachment of signed pieces on a collapse branch) and PERSISTENCE's remaining step …". The physical attachment is section 9's statement, not derived. R725's head state is NARROWED, not DERIVED (correction 10). No computation is needed for this: it is the derivation's own section 9 against the hand-back's word.
   - R487, R661 narrowed: AGREE. R619 narrowed: AGREE AFTER CORRECTION: R619's own statement, "the step from Granularity to the cut cover of COLLAPSE-DEF", is the incoming form, which stays NOT YET UNDERSTOOD; what is derived (content and outcome forms) stands beside it, and msg_948 makes the incoming form unneeded for any total (correction 14).
   - "Registry: neither is a candidate, because both are derived": AGREE AFTER CORRECTION: "in the forms the pages use" (section 10's own words) must stay in the sentence; the physical forms are not derived, and whether they could be stated waits on 9.1 and 9.2 (correction 10). Only the author adds an entry; the derivation says so.
6. **Physics item 8.** Point 6 above: items 1 to 3, 5, 6 AGREE; item 4 AGREE AFTER CORRECTION; one premise to add (the intermediate W⁻ of the textbook account, comparison side). Nothing softened.
7. **The card.**
   - General: yes (every additive commutative group, every finite set of outcomes, every number of wholes and pieces; no number; no place). The class includes FIN: the card's anchor line should name it (correction 12).
   - Sound: yes. The deriver's scratch compiles (my run, exit 0, three standard axioms).
   - Its chance: high. I proved the card's library form myself (`attach_positive_iff_balance`, both directions, on `Decay.Attach` and `Isolated.positiveEvent`), so step 8 is done in scratch, not only "routine".
   - Corrections to the card (correction 12): the library form needs `[Fintype O]` (and `[DecidableEq O]` or `classical`); it meets `attach_goal` for `Isolated.positiveEvent ev w` (the event restricted to its labels of positive odds), not for `ev` itself, where a label of zero odds with no output slot would block it, as `positiveEvent`'s docstring says.
   - For the minimum-chain audit, not a verdict of mine: G7 ("take it away, and some claim is left unproved") holds only while `attach_goal` (DECAY-C2 G3) and the attachment form of question 11 are kept as claims. The derivation itself says no result of the pages needs ATTACH once they take the balance (sections 10, 11), and R725's carried_balance premises are met by AT-2 (ONE-LINE). If the audit keeps no claim on `attach_goal`, the verdict is NOT NEEDED.

---

## 10. Corrections (each to the derivation unless said; none weakens a result)

1. **P3 and AT-4 (i), 6.2, 7, 12 item 1.** Old: "Registry 2.1: … the odds of one event's outcomes add to one (msg_933, HINT) | JUST IS"; "NORM-CHARGE is Σ_o w_o = 1 (registry 2.1)"; "(registry 2.1)". New: "the odds of one event's outcomes add to one: msg_933 (HINT), placed at registry entry 2.1 by an earlier reading (`Wholes.lean`, quark-strange SPEC item 10; UNTRACED as a placement; entry 2.1's text does not hold it); mathematics wherever the odds have ODDS-1's share form (`odds_eq_share_of_physical_volume`)". Why: the registry holds no word "odds".
2. **P16.** Old: "the author's word (msg_1460, msg_1461)". New: "HINT (msg_1460, msg_1461)" (or its axiom status, if adopted, with the place). Why: one of the six labels.
3. **Premise table, new row FIN; section 4 "The class"; 6.1 "What AT-1 says at full strength".** Add: "FIN: the event has finitely many outcomes of positive odds (more exactly: finitely many lists of the wholes' readings on them). DEFINITION of the class, as on file (COLLAPSE-AXIOM's faces `Fin n`; 'every finite set of options', DERIVE-C2-FDR); not derived. Load bearing for AT-1's one family across every outcome (`attach_readings_finite`, CHECK-ATTACH); not needed by B0, AT-2 or the per-outcome form (`transport_iff_balance`)." In 6.1, old: "ATTACH holds for every reading A3 keeps, on every outcome of positive odds of every collapse event." New: "ATTACH holds for every reading A3 keeps, on every outcome of positive odds of every collapse event whose outcomes of positive odds are finitely many (FIN); without FIN it holds outcome by outcome, with the pieces chosen for each outcome (`transport_iff_balance`)."
4. **B0's carrier (sections 1, 5, 13).** Add "(collapse-decay's draft, not placed)" beside `decay_totals_of_conservation` where it is cited without it.
5. **6.1 "Why the pairs are there", 6.3's last line, law list row "Pair creation", 12 item 4, 14 item 2, 16.** Old: "observed channels need them" / "which observed channels require" / "Observed decays need such pairs". New: "observed channels need created pieces whose values add to zero (on the pages' divisions); opposite pairs are one form of them that suffices (AT-1); a created family with no opposite pair in it, (+1, +1, −2), also attaches the neutron's thirds (CHECK-ATTACH A5)."
6. **AT-3 (ii) (sections 1 and 6.3).** Old: "every outcome on which every incoming piece reads 0 in some component of A and some outgoing whole does not". New: "every outcome on which, in one component c of A, every incoming piece reads 0 and some outgoing whole does not". Why: with a component per piece the statement is false (CHECK-ATTACH D2).
7. **AT-4 (ii).** Add the carriers for EXCL and NOLOSS on the outcomes of positive odds only: `exclusive_slot`, `Quarks.Up.Anti.Lemma.one_slot`, `exactly_one_occupant`, `exactly_one_of_persist`; `norm_exact`, `norm_exact_noloss` take them on every outcome.
8. **0.3, section 4 (PERSISTENCE in the content sense), 8.1, 10, 16, and the hand-back.** Old: "the author's sense of "lost"" / "the author's "lost", msg_948" / "your sense of "lost"". New: "the content sense of "lost" (a total going down), the session's definition that the author accepted with "please do this" (msg_948, after his msg_947: "Maybe start by defining what you mean by lost.")".
9. **0.2.** Mark the three cuts with "…": msg_933 after "by definition." (his message goes on); msg_956 before "I supppose" ("That said, …"); msg_948's quoted question (its last sentence, "That route is already proved in Lean, so it should cost little or no Codex.", is omitted).
10. **The hand-back's summary** (not the derivation): "R725 derived" → "R725 NARROWED: the premises of `carried_balance` and the attachment form DERIVED (AT-2, AT-1 on B0, AT-1 with FIN); PERSISTENCE's remaining step DERIVED in the content sense (AT-5); the physical attachment NOT YET UNDERSTOOD (section 9)". And "Registry: neither is a candidate, because both are derived" → "Registry: in the forms the pages use, neither is a candidate, because both are derived; the physical forms are not derived (section 9). The decision is the author's." In section 11, R725's state, add "head state: NARROWED".
11. **Section 12, item 4.** Add: "What would decide: an observation that reads an incoming piece in an outgoing whole independently of the outgoing readings; none is on file (9.3)." Add an item 7: "The intermediate whole of the textbook account of a decay (the neutron's: a down quark turning into an up quark with a W⁻, which then turns into e⁻ ν̄), IMPORT, comparison side: a sequence of states in time. B0 compares the incoming content with the outcome of one event (OE-1). Nothing here decides whether a decay is one collapse event or several; B0 holds at each event either way."
12. **The card `R725_attach_with_pairs_of_balance.md`.** Library form: add `[Fintype O]` (and `[DecidableEq O]` or `classical`); say that it meets `attach_goal (Isolated.positiveEvent ev w) T z (fun o => w o.val) charge`, the event restricted to its labels of positive odds, not `attach_goal ev …`; step 8: "proved in scratch by CHECK-ATTACH (`attach_positive_iff_balance`, `LEAN\patterns_codex2\check_attach\CheckAttach.lean`)"; anchor line: name FIN. Minimum-chain note as in point 7.
13. **The hand-back's first bullet and the 1 table row AT-1.** Add after "created at the event": "(their values read from the outcome's own readings, so the attachment says nothing beyond the balance)" and "on finitely many outcomes of positive odds (FIN)".
14. **Section 11.** quark-strange and R487: add "(the K_F narrowing to R608 was on file: R487 and R608, after_flavour_kept; this derivation adds the reason: AT-2 with D6)". attr-antiparticle: add "the stop R7 stands: generating annihilation and creation needs the incoming form (COLLAPSE-DEF's cut cover), not yet understood". R619: old "NARROWED: DERIVED in the content and outcome forms; the incoming form NOT YET UNDERSTOOD"; new "its own statement (the step to COLLAPSE-DEF's cut cover, the incoming form) NOT YET UNDERSTOOD and not needed for any total (msg_948); beside it DERIVED: the content form (AT-5) and the outcome form (O1)".

## 11. Narrowings, listed apart (what, where, why)

1. **What:** AT-1's full-strength sentence "ATTACH holds for every reading A3 keeps, on every outcome of positive odds of every collapse event" is narrowed to events with finitely many outcomes of positive odds (or finitely many reading lists on them). **Where:** 6.1, section 1's row AT-1, the hand-back's first bullet. **Why:** `attach_readings_finite` (general, proved in my scratch Lean): one finite family attaching on every outcome makes the wholes' readings on those outcomes a finite set; where a kept reading takes infinitely many values on the outcomes of positive odds (the momenta of the wholes of a decay into three or more wholes, if its outcomes are not finitely many), the one-family form fails. Nothing on file derives that an event's outcomes are finite. What is not narrowed: B0, AT-2, and the per-outcome form.
2. **What:** R725's head state, DERIVED → NARROWED (and section 10's sentence keeps "in the forms the pages use"). **Where:** the hand-back. **Why:** R725's own statement names "the physical attachment", which section 9 states as not yet understood. This narrows only the hand-back; the derivation's own row already carries the qualifier.

No other statement is weakened; every correction above names its reason.

## 12. What is not yet understood (exact statements)

- Whether the outcomes of positive odds of one collapse event are finitely many (or carry finitely many lists of kept readings). Not on file (catalog below).
- Section 9's three statements stand as the derivation words them: the composition of J_U (row C28); the identification of an old piece with a part of the new configuration (X-20, X-21); an observation that reads it (none on file).

Catalog: searched "a collapse event has finitely many outcomes of positive odds"; nearest: SETTLED:the-odds-of-the-collapse-follow, MSG:918, MSG:919. Searched "the set of options of one collapse is finite"; nearest: MSG:919, DERIVE-C2-FDR line 183 ("every finite set of options"), DERIVE-C2 line 300. Searched "one family of pieces attaches on every outcome at once needs finitely many outcomes"; nearest: DERIVE-OPT FIBRE-ASSEMBLY, MSG:846, MSG:918. None states or derives that an event's outcomes are finite. Searched: "finite/infinite (number|set) of (options|outcomes|possib)", "infinitely many (options|outcomes|ways)" in `GR-Dec 3\chris_words\` and ARC; found only msg_846 (a session line about splitting a whole), not on this.

## 13. The unfounded objections (the derivation's section 14), as checked

Items 1 to 10 are answered at the places named, with these notes: item 1 is answered only with the qualifier that the physical attachment is not derived (correction 10 keeps it in every summary); item 2's answer should add that the pieces' values are read from the outcome and that they need only add to zero (correction 5). One objection is founded and is not on the list: "One family across every outcome needs finitely many outcomes" (narrowing 1).

## 14. For the author

Nothing is asked. Told: (1) the attachment holds, as the derivation says, wherever the totals add up; it needs that an event have finitely many possible outcomes, which nothing on file yet derives, and outcome by outcome it holds without that; (2) the sense of "lost" used is the one you accepted with "please do this" (msg_948); (3) R725 is narrowed, not closed: the physical attachment is still not yet understood.

## 15. Checks of this file

`GR\project\tools\check_words.py` on this file (04:24 PST): 0 in its own sentences, 0 in Lean names, 0 in quoted words; exit 0. No other file of the repository was changed; the fetched sources are in their new folder.
