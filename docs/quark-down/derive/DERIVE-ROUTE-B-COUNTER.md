# DERIVE-ROUTE-B-COUNTER: every H-ADD family that holds the four Δ readings, with its shares, and the members the proton's reading keeps (R723)

**State: CHECKED AND FIXED, Sunday 6 December 2026, fixed 21:30 to 21:45 PST (by `date`; FIX-HOLD-P).** THEORY_COMMON read. Checked by CHECK-HOLD-P (`reviews\CHECK-HOLD-P.md`, section 4): every statement agrees, one after correction (section 6 and Step 4's last paragraph); none does not agree. Its corrections C723-1 to C723-6 applied in its words, each marked [Fix C723-n] where it places it (C723-5, C723-6 in the card); its two objections for R723 added to section 11 [Fix §5]. Two narrowings, each said in section 12 with what, where, why and where the mathematics derives it: C723-1 (what the readings do not carry is the Δ whole's number of shares; the proton's three shares are NUCLEON-ADD's own form, a premise) and C723-3 (the two directions of SA-8's test: the nucleons test the Δ class without DN_exhaust; the Δ readings test the nucleons' value without it only as "q_d rational with −1 < q_d < 0"; the sharp test needs DN_exhaust). C723-2 names the line where the agreement with the comparison theory's shares enters (Step 2, through two UNTRACED premises; it decides nothing). The unreviewed laws and imports the results rest on are unchanged: H-ADD, NUCLEON-ADD, DN_exhaust (UNTRACED). Scripts after the fix: `scripts\route_b_counter.py` ALL CHECKS PASS, output byte-identical to the stored one; the check's `r723_check.py` ALL CHECKS PASS, byte-identical; the card's statements compiled again (`LEAN\patterns_codex2\fix_hold_p\FixR723.lean`, standard axioms only). The card's gate line: re-gate: GO (CHECK-HOLD-P). `GR\project\tools\check_words.py` after the fix: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words, on this file and on the card. NEXT: the gate run again on the card.

**State as first written (HOLD-DERIVE-P), kept as the record: (Sun 6 Dec 2026, written 20:17 to 20:35 PST, by `date`; HOLD-DERIVE-P).** THEORY_COMMON read. GR_PROMPT.md read (this derivation uses no conservation statement, clock rate, gravity or causal boundary; no item of A3 is used). DONE: the derivation the pre-proof gate found owed for R723 (`reviews\PRE-PROOF-GATE-W2.md`, row R723: "the derivation T1 of the whole class and of which members NUCLEON-ADD keeps"), in the general case first; its exact checks (`scripts\route_b_counter.py`, output beside it: ALL CHECKS PASS); the card's Lean compiled in scratch (`LEAN\patterns_codex2\hold_derive_p\RouteBCounter.lean`, `lake env lean`, standard axioms only); the card `proof_cards\R723_route_b_counter.md` updated in place. NEXT: the independent check (T2); the gate run again on the card. Nothing else changed: no register, registry, FROZEN.json or page edited; no `lake build`.

**Read, with the version.** `specs\THEORY_COMMON.md` whole; `PREMISE_RULE.md`, `PROOF_GATE.md`, `GR_PROMPT.md` whole; `specs\PRE_PROOF_GATE.md` whole; `specs\THEORY_STEP_BRIEFS.md` T1; the model `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`. The gate's entry for R723 (`reviews\PRE-PROOF-GATE-W2.json`, `.md`); the register's row R723 and the rows R444, R445 (`plan\OPEN_PROOFS_REGISTER.json`). `docs\quark-down\SPEC.md` lines 28, 33, 42, 44, 72 (c2 and its counterexample). Lean (read, not changed), ROOT-L `quarks\Quarks\`: `Core\Premises.lean` lines 440 to 491 (`H_ADD`, `DN_exhaust`); `Down\Electric.lean` lines 1 to 120 (`family_law`, `four_positions`, `family_realized`, `incomplete_family`, `five_member_upper`, `five_member_lower`, `five_member_keeps_rows`); `Down\Targets\Electric.lean` lines 1 to 29 (`family_inverse_goal`); `Down\Wholes.lean` lines 40 to 80 (`nucleon_inverse`, `extensions_against_nucleon`). The author's msg_1028 (archive `wp10_gr\chris_words_2026-11-12\`). About 70 KB in all. Nothing of the first paper is used.

---

## 0. The result in brief

1. **General statement (every N ≥ 1, every reading r, every run).** On H-ADD (q_u = q_d + 1 and a whole of N shares with k lower-type shares reads Q(k) = (N − k)q_u + kq_d), one reading Q(k₀) = r at one position k₀ ≤ N fixes both shares: **q_u = (r + k₀)/N, q_d = (r + k₀ − N)/N**, and then every reading of the family follows, Q(k₀ + i) = r − i. Conversely every N ≥ 1, every k₀ ≤ N and every real r give such a family. So a run of readings r, r − 1, …, r − M + 1 at M consecutive positions fixes nothing beyond its first reading and its position: the shares depend on (N, k₀) and on r alone.
2. **NUCLEON-ADD keeps a family exactly when N(P + 1) = 3(r + k₀)**, P the proton's reading 2q_u + q_d; on H-ADD it fixes q_d = (P − 2)/3 by itself (R444's content).
3. **The instance: the four Δ readings 2, 1, 0, −1 (r = 2, a run of four, so N ≥ 3 and 0 ≤ k₀ ≤ N − 3).** The values of q_d over the whole class are **exactly the rational numbers strictly between −1 and 0**: q_d = −j/N with 1 ≤ j = N − 2 − k₀ ≤ N − 2; a value −p/q in lowest terms occurs exactly at the N = tq with (q − p)t ≥ 2, so at infinitely many N (the least N is q when q − p ≥ 2 and 2q when q − p = 1). So without DN_exhaust the four Δ readings on H-ADD do not fix q_d, over the whole class (the general counterexample to route B that the proof gate's 5a asks for).
4. **With the proton's reading P = 1:** NUCLEON-ADD keeps **exactly the families with 3 ∣ N and k₀ = 2N/3 − 2** (N = 3, 6, 9, …), each with q_u = 2/3, q_d = −1/3, and excludes every other member of the class. So the proton's reading fixes the shares and leaves the number of shares N, and the number of members N + 1, not fixed: it keeps infinitely many families, all at the same shares.
5. **The instances on file:** DN_exhaust (members = N + 1 = 4) gives N = 3, k₀ = 0, (2/3, −1/3) (`delta_inverse`, `family_realized`); `five_member_upper` is (N, k₀) = (4, 1), shares (3/4, −1/4); `five_member_lower` is (4, 0), shares (1/2, −1/2); `extensions_against_nucleon` is item 4 at N = 4 (3 ∤ 4). Each is a substitution into items 1 to 4.

What the result rests on that is not reviewed: H-ADD (UNTRACED) for every item; NUCLEON-ADD (UNTRACED) for items 2 and 4; the Δ charges (BNC-E01, OBSERVED as reported) and the proton's charge (AN-8, OBSERVED) as the instance's inputs; DN_exhaust (UNTRACED) for the one instance that uses it. Items 1 to 3 rest on H-ADD alone.

---

## 1. The author's words (HINT, word for word) and his setup

- The author (1 December 2026, msg_1028), to the session's line "My recommendation now: SA-8 cites both routes rather than picking a main one. They agree, and between them the nucleons and the Δ test each other.": "Agreed"
- The author (3 December 2026, 09:51 PST, `PROOF_GATE.md`): "The counter example has to be a general case. But, you can add an none load bearing illustrative, toy examples and toy calculation of a simple counter example that illustrated the generatic counter-example."
- The author (3 December 2026, msg_1199, `PROOF_GATE.md`): "It must cover N bodies of arbitrary shape."

**His setup, stated before any calculation (PREMISE_RULE 10).** The share charges of the down and the up are fixed and tested by two routes: route A, the nucleons' readings (NUCLEON-ADD), and route B, the Δ family's four readings with H-ADD and DN_exhaust (SA-8, both routes cited, msg_1028). This derivation answers the one question the gate left open for route B: over the whole class of H-ADD families that hold the four Δ readings, without DN_exhaust, what q_d is, and which members route A keeps. Nothing here changes the setup: H-ADD, NUCLEON-ADD and DN_exhaust are carried as the hypotheses they are, and no observation is added.

Searched (both archives, `git grep -n -i --no-index`): `Agreed` (msg_1025, msg_1028, msg_1035, msg_1176, msg_1415; msg_1028 is SA-8's), `counter example` (PROOF_GATE's quotations). Catalog: searched "H-ADD family with four consecutive readings 2 1 0 -1 shares q_d for every N"; nearest: SPEC:quark-down:hacfa3f7d (c2 and its counterexample, `docs\quark-down\SPEC.md`:72); SPEC:quark-down:3.3; and "which extensions of the Delta family the proton reading excludes"; nearest: SPEC:quark-down:h5bca1e7b (`SPEC.md`:42: "Which members of the whole class of extensions the nucleon route excludes is c2's derivation; nothing is claimed for them here"). No statement on file gives items 1 to 4: the gate's check 4 (PASS) is re-confirmed.

---

## 2. Premises, labels and the law list

| Premise | Where it is used | Label and source |
|---|---|---|
| H-ADD: q_u = q_d + 1, and Q(k) = (N − k)q_u + kq_d for k = 0, …, N | every item | UNTRACED (`Core.Premises.H_ADD`, DN-P17, `III-down.md` section 3) |
| NUCLEON-ADD: the proton reads 2q_u + q_d (and the neutron q_u + 2q_d) | items 2, 4 | UNTRACED (`Down.Wholes.nucleon_inverse`'s hypotheses; QS-13) |
| DN_exhaust: the family has exactly N + 1 members | the one instance of item 5 that uses it | UNTRACED (`Core.Premises.DN_exhaust`; the same premise as DELTA-EXHAUST) |
| The four Δ readings 2, 1, 0, −1 in units of the proton's charge, at consecutive positions | the instance (items 3 to 5) | OBSERVED as reported (BNC-E01; `Down.Electric.four_positions` reads them from `Row.rosterQ`) |
| The proton's reading P = 1 in its own unit | items 4, 5 | OBSERVED (AN-8; the unit) |
| N, k₀ natural numbers; N ≥ 1 | every item | the class (a whole has a whole number of shares, the family a whole number of positions: the definitions of H-ADD) |

**Law list.**

| Law | Label | What rests on it | Disposition |
|---|---|---|---|
| H-ADD (two types, shares one unit apart, readings additive) | UNTRACED | items 1 to 5 | already on the law list (quark-down, quark-attributes); every result here is stated *on H-ADD* |
| NUCLEON-ADD (the proton's and neutron's readings as sums of shares) | UNTRACED | items 2, 4 | already on the law list; stated *on NUCLEON-ADD* |
| DN_exhaust (four members exhaust the Δ family) | UNTRACED | the instance (N = 3) only | already on the law list; nothing in items 1 to 4 rests on it |

No conservation statement, clock rate, gravity, causal boundary or law of established physics enters. **Unreviewed laws and imports the results rest on:** H-ADD (every item), NUCLEON-ADD (items 2, 4), DN_exhaust (one instance). No IMPORT.

---

## 3. Notation and the class

A family is (N, q_u, q_d, Q) with N ∈ ℕ, N ≥ 1, q_u, q_d ∈ ℝ, Q : {0, …, N} → ℝ, meeting H-ADD. A run of length M ≥ 1 is M consecutive positions k₀, …, k₀ + M − 1 ≤ N with Q(k₀ + i) = r − i for i < M (the readings must drop by one at each position: item 1 shows every H-ADD family does so). The class 𝔉(r, M) is every family with such a run, for every N and every k₀. The instance class 𝔉(2, 4) is every family whose readings hold 2, 1, 0, −1 at four consecutive positions; it needs N ≥ 3. [Fix C723-4] On H-ADD the readings fall by one at each position, so any family whose readings include the four values 2, 1, 0, −1 holds them at four consecutive positions in that order: the class is every H-ADD family whose readings include the four Δ readings.

The class is general in N (every whole number of shares), in k₀ (every position), in r (every reading) and in M (every run length). The numbers 2, 1, 0, −1 and 1 enter only as the observed inputs of the instance (the number test: inputs substituted into the general statement; G3).

---

## 4. The derivation

### Step 1. One reading fixes both shares (general: every N ≥ 1, every k₀ ≤ N, every r)

From H-ADD, Q(k) = (N − k)q_u + kq_d = Nq_u − k(q_u − q_d) = Nq_u − k (`family_law`, GENERAL). So Q(k₀) = r gives Nq_u = r + k₀, and with N ≥ 1:

  q_u = (r + k₀)/N,  q_d = q_u − 1 = (r + k₀ − N)/N.

Every other reading follows: Q(k₀ + i) = Nq_u − k₀ − i = r − i for every i with k₀ + i ≤ N (and Q(k) = r + k₀ − k at every position). So a run of M readings carries exactly the information of its first reading and its position; its other M − 1 readings are implied. Conversely, for every N ≥ 1, every k₀ ≤ N and every real r, the shares above with Q(k) = r + k₀ − k meet H-ADD and hold the run of every length M ≤ N − k₀ + 1. DERIVED (algebra on H-ADD). In Lean (scratch): `hadd_run_shares`, `hadd_run_readings`, `hadd_run_exists`.

### Step 2. What NUCLEON-ADD keeps (general: every P)

On H-ADD, 2q_u + q_d = P gives 3q_d + 2 = P, so q_d = (P − 2)/3 and q_u = (P + 1)/3: one pair for every P (R444's content). A family of 𝔉(r, M) is kept exactly when (r + k₀ − N)/N = (P − 2)/3, that is, multiplying by 3N ≠ 0,

  **N(P + 1) = 3(r + k₀).**

DERIVED (algebra on H-ADD and NUCLEON-ADD). In Lean (scratch): `nucleon_keeps_iff`.

### Step 3. The instance class 𝔉(2, 4): every q_d it allows

With r = 2 and a run of four, N ≥ 3 and 0 ≤ k₀ ≤ N − 3, and Step 1 gives q_d = (2 + k₀ − N)/N = −j/N with j = N − 2 − k₀, so 1 ≤ j ≤ N − 2. Hence:

- every q_d of the class is rational with −1 < q_d < 0 (since 1 ≤ j ≤ N − 2 < N);
- every rational x with −1 < x < 0 occurs: write x = −p/q in lowest terms, 1 ≤ p ≤ q − 1; take N = 2q, j = 2p, k₀ = 2q − 2 − 2p ≥ 0 (as p ≤ q − 1);
- exactly where: −j/N = −p/q in lowest terms means N = tq and j = tp for a whole t ≥ 1, and j ≤ N − 2 means (q − p)t ≥ 2. So x occurs at every N = tq with (q − p)t ≥ 2: at infinitely many N, the least being q when q − p ≥ 2 and 2q when q − p = 1. Each such N carries exactly one family (k₀ = N − 2 − tp).

So **the four Δ readings on H-ADD, without DN_exhaust, allow exactly the rational q_d in (−1, 0)**, and the up's share q_u = q_d + 1 exactly the rationals in (0, 1). This is the general counterexample (PROOF_GATE 5a) to "the four Δ readings fix q_d": the whole class 𝔉(2, 4), every N ≥ 3, every position, not one chosen extension. DERIVED. Checked exactly for every N up to 240 (28 441 families, 17 423 distinct values of q_d; every value −p/q with q ≤ 120 at exactly the N predicted). In Lean (scratch): `delta_class_qd_set` (the set equality over ℚ).

### Step 4. What the proton's reading keeps of 𝔉(2, 4)

With r = 2 and P = 1, Step 2's condition is 2N = 3(2 + k₀), that is 2N = 6 + 3k₀ in whole numbers. So k₀ is even, k₀ = 2m, N = 3 + 3m, m ≥ 0; and k₀ ≤ N − 3 holds (2m ≤ 3m). **NUCLEON-ADD keeps exactly the families with 3 ∣ N and k₀ = 2N/3 − 2**: N = 3, 6, 9, …, each with q_u = 2/3, q_d = −1/3 (Step 2 at P = 1), and on each the four Δ readings sit at positions 2N/3 − 2 to 2N/3 + 1. Every other member of 𝔉(2, 4) is excluded. Equivalently: the kept members are the families with q_d = −1/3, that is j/N = 1/3. DERIVED. Checked exactly up to N = 240 (80 kept families, all at (2/3, −1/3)). In Lean (scratch): `delta_nucleon_keeps_iff`.

So the proton's reading does what the Δ family alone cannot: it fixes the shares. It does not fix N or the number of members: a whole of six shares with q_u = 2/3, q_d = −1/3 reads Q(k) = 4 − k (k = 0, …, 6: 4, 3, 2, 1, 0, −1, −2) and holds the four Δ readings at k = 2, …, 5. [Fix C723-3] What fixes N = 3 on file is DN_exhaust (four members) or another observation. The two directions of SA-8's test differ: the nucleons test the Δ class without DN_exhaust (the proton's reading excludes every member with 3 ∤ N or k₀ ≠ 2N/3 − 2, the two five-member extensions among them; for other readings no member is kept, so the test could fail); the Δ readings test the nucleons' value without DN_exhaust only as far as "q_d rational with −1 < q_d < 0"; the sharp test, q_d = −1/3 from the Δ readings, needs DN_exhaust.

---

## 5. The instances (each a substitution; no number of its own)

| Lean on file | (N, k₀) | Shares by Step 1 | Kept by Step 4? |
|---|---|---|---|
| `family_realized`, `delta_inverse` (with DN_exhaust: N + 1 = 4) | (3, 0) | (2/3, −1/3) | yes (3 ∣ 3, k₀ = 0) |
| `five_member_upper` | (4, 1) | (3/4, −1/4), reads 3 − k | no (3 ∤ 4); proton reading 5/4 |
| `five_member_lower` | (4, 0) | (1/2, −1/2), reads 2 − k | no; proton reading 1/2 |
| `five_member_keeps_rows` | (4, 1) and (4, 0) | the two families' readings | — |
| `extensions_against_nucleon` | both five-member families excluded, (3, 0) kept | | Step 4 at N = 4 and N = 3 |
| `incomplete_family` | the readings 2 − k inside families of four shares (shares 1/2, 3/4) | | — |

Each line is Step 1 or Step 4 with the numbers substituted; with the general statement written, the two five-member theorems are its instances (or, on the author's word, toy calculations: `quark-down` SPEC line 28, T = 2 "if the five-member witnesses stay as c2's toy calculation, listed to him").

---

## 6. Exactly where this goes against established physics

- **Premise (established physics, the quark model; IMPORT): the baryons are wholes of exactly three shares; the Δ quartet is the four charge states of three shares of two types; the share charges are 2/3 and −1/3.** **Bridge:** where both are defined, the theory's route A agrees: on H-ADD and NUCLEON-ADD the shares are (2/3, −1/3) (Step 2). [Fix C723-2] They enter at Step 2 through NUCLEON-ADD's coefficients 2 and 1 and H-ADD's gap q_u − q_d = 1, both UNTRACED, at P = 1; the agreement is carried by those premises, not derived from the three objects, and decides nothing. **What the mathematics shows:** the four Δ readings on H-ADD do not fix the shares (Step 3: every rational q_d in (−1, 0) is allowed), and the proton's reading fixes the shares and not the number of shares (Step 4: every N that is a multiple of three is kept). [Fix C723-1] So the number of shares of the Δ whole is not carried by the readings 2, 1, 0, −1 and the proton's 1 on H-ADD and NUCLEON-ADD; on file it is carried by DN_exhaust (UNTRACED) or by an observation not yet named here. Three shares for the proton is NUCLEON-ADD's own form (2q_u + q_d: two shares of one type, one of the other), UNTRACED, the same content as the comparison theory's uud (IMPORT): it enters route A as a premise, not as a reading. The burden is on the premise "exactly three", not on this result. **Deciding observation:** a fifth member of the Δ family (a whole reading 3 or −2 with the Δ's other readings), or the search coverage that excludes one (`quark-down` SPEC a9: "the search coverage for a fifth Δ state", For Codex); none is on file.

---

## 7. What is not yet understood, exactly

Nothing in items 1 to 4 stops: each is algebra on its hypotheses, proved for every member of its class. What the readings on file leave open is stated, not closed: the number of shares N of a Δ whole is not fixed by the four Δ readings and the proton's reading on H-ADD (Step 4); on file it rests on DN_exhaust (UNTRACED), whose search coverage is not supplied (`Down.Targets.Electric` docstring: "an observational input whose search coverage is not supplied"). Nothing is offered to close it.

---

## 8. The Lean obligation (the card, `proof_cards\R723_route_b_counter.md`)

`route_b_counter`, in ROOT-L, the module `quarks\Quarks\Down\` (beside `Electric.lean`), importing `Quarks.Core.Premises`:

1. `hadd_run_shares` (GENERAL): `0 < N → H_ADD N qu qd Q → k₀ ≤ N → Q k₀ = r → qu = (r + k₀)/N ∧ qd = (r + k₀ − N)/N`.
2. `hadd_run_readings` (GENERAL): `H_ADD N qu qd Q → Q k₀ = r → ∀ i, k₀ + i ≤ N → Q (k₀ + i) = r − i`.
3. `hadd_run_exists` (GENERAL): every `N ≥ 1`, `k₀`, `r` carries a family.
4. `nucleon_keeps_iff` (GENERAL): on 1's hypotheses, `2qu + qd = P ↔ N(P + 1) = 3(r + k₀)`.
5. `delta_class_qd_set` (the instance's set, over ℚ): `(−1 < x ∧ x < 0) ↔ ∃ N k₀, 3 ≤ N ∧ k₀ + 3 ≤ N ∧ x = (2 + k₀ − N)/N`.
6. `delta_nucleon_keeps_iff` (instance of 4 at r = 2, P = 1): `2qu + qd = 1 ↔ 2N = 6 + 3k₀`.
7. Instances: `five_member_upper`, `five_member_lower`, `five_member_keeps_rows`, `extensions_against_nucleon`, `delta_inverse` re-proved as substitutions (docstrings "Instance of `nucleon_keeps_iff` …").

All six statements compiled in scratch with `lake env lean` (file named in the state line; axioms `propext`, `Classical.choice`, `Quot.sound`). Mathlib used: `field_simp`, `linarith`, `omega`, `Rat.num_div_den`, `Rat.num_neg`, `Rat.den_pos`, `lt_div_iff₀`, `div_lt_iff₀`, `Nat.cast_sub`. Chance: **LIKELY**.

---

## 9. Checks run, and precision

`scripts\route_b_counter.py` (exact: `fractions.Fraction` and sympy rationals), output `scripts\route_b_counter_output.txt`: A, the general solution of Step 1 (symbolic); B, Step 2's condition (symbolic); C, the instance enumerated for N = 3 to 240 and every k₀ (Step 3's set, the N of every value −p/q with q ≤ 120, Step 4's kept members); D, the witnesses on file. ALL CHECKS PASS. Every number is exact (whole numbers and fractions); no value is rounded; no measured value with an uncertainty enters (the readings are whole multiples of the proton's charge as BNC-E01 and AN-8 report them).

---

## 10. The proof gate, G1 to G10

- G1 Claim: `quark-down` C2 / 3.3 DN-COVER over the whole class (register R723; SPEC line 72).
- G2 Not already proved: searched (catalog, section 1; the patterns root by name: `family_inverse_goal`, `H_ADD`, `five_member_*`); the witnesses on file are instances (section 5).
- G3 General: every N ≥ 1 (≥ 3 for the run of four), every k₀, every r, every run length, every P; the numbers 2, 1, 0, −1, 1 are observed inputs substituted. GENERAL.
- G4 No special place: none (no place enters).
- G5 Not one objection: it replaces two chosen extensions by the whole class.
- G6 Not weaker: it shows what `five_member_upper`, `five_member_lower`, `five_member_keeps_rows` and `extensions_against_nucleon` show, at every N.
- G7 Needed: without it DN-COVER rests on two witnesses (SPECIFIC).
- G8 Reported: N = 1 new general statement (with its parts 1 to 6), S = 0, W = 0, T = 0 (the two five-member theorems become instances; if kept as toys, T = 2, listed to the author by the SPEC).
- G9 Physics proof: this file is its physics derivation.
- G10 Reviewed: the check (T2) gets G1 to G9.

---

## 11. Objections, with the place that answers each

1. *"The four Δ readings fix q_d = −1/3."* Unfounded without DN_exhaust: Step 3 (every rational q_d in (−1, 0)).
2. *"The proton's reading fixes the number of shares."* Unfounded: Step 4 (every N = 3m keeps the shares (2/3, −1/3)).
3. *"Two chosen extensions do not show the general case."* Answered: Steps 3 and 4 cover every N and every position.
4. *"The run of four carries more than its first reading."* Unfounded on H-ADD: Step 1 (Q(k₀ + i) = r − i follows from one reading).
5. [Fix §5] *"The shares are the quark model's, so the result is imported, or so it is confirmed."* Both readings are the pull: the shares enter at Step 2 through two UNTRACED premises, and the agreement decides nothing (CHECK-HOLD-P 4.7; C723-2).
6. [Fix §5] *"The proton's reading cannot test the Δ family."* It can fail for other readings (CHECK-HOLD-P 4.8).

---

## 12. Corrections applied

FIX-HOLD-P, Sunday 6 December 2026, from 21:30 PST (by `date`). Source: `TR\reviews\CHECK-HOLD-P.md`, its corrections C723-1 to C723-6 (its 4.10), its two narrowings for R723 (its section 6: C723-1, C723-3), its unfounded objections for R723 (its section 5, "added by this check to each derivation's section 11") and its re-gate (its 4.11 and 8). The check finds no statement that does not agree. Each change stands where the check places it, in the check's words, marked [Fix C723-n]; the two objections are marked [Fix §5] (their "4.7" and "4.8" written "CHECK-HOLD-P 4.7", "CHECK-HOLD-P 4.8", since they name the check's sections). "Script X" below is a line of the check's script `TR\reviews\CHECK-HOLD-P_work\r723_check.py`. Copies before the fix, beside each file: `DERIVE-ROUTE-B-COUNTER.before_fix.md` (sha256 `3a2b686a…93ee`), `TR\proof_cards\R723_route_b_counter.before_fix.md` (`9dc6448e…a7d4`); the card after the fix: `b31a2c24…038c`. Two narrowings (C723-1; C723-3, part widening, part narrowing); three widenings (C723-4, and C723-5, C723-6 in the card); C723-2 names the line where an agreement enters.

- **[Fix C723-1] (narrowing 1)** §6: the sentence beginning "So "three shares per baryon"" replaced by the check's two sentences.
- **[Fix C723-2]** §6: the check's sentence added after the Bridge sentence ("… the shares are (2/3, −1/3) (Step 2).").
- **[Fix C723-3] (narrowing 2; part widening)** §4 Step 4, the last paragraph: the old sentence replaced by the check's words. Carried by: scripts B, C3 and E; Step 2, Step 3, Step 4.
- **[Fix C723-4] (a widening)** §3, the class: the check's sentence after "it needs N ≥ 3". Carried by: script C0 (on H-ADD the values 2, 1, 0, −1 can sit only at four consecutive positions in that order, N ≤ 40, q_d on a 1/N grid), with Step 1's Q(k) = r + k₀ − k.
- **[Fix C723-5] (a widening, in the card)** The card's Output: 5′ `delta_class_qd_set_hadd`, in the checker's compiled text (`LEAN\patterns_codex2\check_hold_p\CheckR723.lean`); pseudo code 6′ in the check's words.
- **[Fix C723-6]** The card's statement 6: `kept_iff` (`omega`), in the checker's compiled text, after the parenthesis it carries; `omega` added at the end of pseudo code step 7.
- **[Fix §5]** §11: objections 5 and 6, in the words of the check's section 5.
- The card's gate line: "re-gate: GO (CHECK-HOLD-P)", with C723-5, C723-6 in the card.

**Physics item 9, in so many words: what was narrowed, where, why, and where the mathematics derives it.** The premise of general relativity a narrower wording would assume: none (the check, 4.6: no premise of general relativity is touched). The burden stays on the premise "exactly three" (§6).
1. **C723-1.** What: ""three shares per baryon" is not carried by the readings 2, 1, 0, −1 and the proton's 1 on H-ADD; on file it is carried by DN_exhaust (UNTRACED), by the comparison theory's contents uud, udd (IMPORT), or by an observation not yet named here" now reads: the number of shares of the Δ whole is not carried by those readings on H-ADD and NUCLEON-ADD; on file it is carried by DN_exhaust (UNTRACED) or by an observation not yet named here; three shares for the proton is NUCLEON-ADD's own form (2q_u + q_d), UNTRACED, the same content as the comparison theory's uud (IMPORT), and enters route A as a premise, not as a reading. Where: §6. Why: the old sentence is wider than the mathematics (the check, 4.4 and 4.10). Derived: Step 4 (the proton's reading keeps every N that is a multiple of three, all at (2/3, −1/3); script C3); NUCLEON-ADD's form, §2. Not narrowed: Steps 1 to 4.
2. **C723-3.** What: "the two routes of SA-8 test each other only through that premise" replaced by the two directions: the nucleons test the Δ class without DN_exhaust (wider than the old words, and a test that could fail); the Δ readings test the nucleons' value without DN_exhaust only as far as "q_d rational with −1 < q_d < 0"; the sharp test, q_d = −1/3 from the Δ readings, needs DN_exhaust. Where: §4 Step 4. Why: both directions computed (the check, 4.8; scripts B, C3, E); the old words read against the line the author agreed to (msg_1028, §1) by more than the mathematics shows (the check, 4.5). Derived: Step 2 and Step 4 (the nucleons' test; for other readings the kept set is empty, the check's example r = 2, P = 2); Step 3 (the interval). The new words keep the line msg_1028 agreed: each direction is a test, with the premises it needs named.

**Left as written** (a sentence that states a corrected result at a place the check does not name; listed, not changed):
- C723-1 and C723-2: §2's rows H-ADD and NUCLEON-ADD (the table does not say that NUCLEON-ADD's form 2q_u + q_d writes the proton as three shares, the comparison theory's uud, nor that H-ADD's gap q_u − q_d = 1 is the comparison theory's difference of share charges: the check, 4.1, carried into §6 by C723-1 and C723-2 only).
- C723-4: §0 item 3 ("r = 2, a run of four"); §2's row "The four Δ readings 2, 1, 0, −1 in units of the proton's charge, at consecutive positions" (on H-ADD "consecutive" adds no premise).
- C723-5: §8, the derivation's own list of the card's statements (no `delta_class_qd_set_hadd`; "All six statements compiled in scratch"); Step 3's "In Lean (scratch): `delta_class_qd_set` (the set equality over ℚ)"; the card's Name line ("six statements; the first four GENERAL, the last two the instance's"), its Mathlib line and its Test case.
- Out of date, not named: §9, which describes the script as first run (this section gives the run after the fix).

**Candidates for the next check** (a change that seems to follow from a correction; none applied):
1. From C723-1, C723-2: NUCLEON-ADD's and H-ADD's content (uud; the unit difference of the share charges) in §2's premise rows.
2. From C723-4: "at consecutive positions" in §2's row and "a run of four" in §0 item 3.
3. From C723-5, C723-6: the number of statements in §8 and in the card's Name line; `delta_class_qd_set_hadd` as the Lean carrier in Step 3.

**Not corrections, not carried in:** the check's 4.9 (what is not yet understood, confirmed as §7 states it); its section 7 (for the author: none).

**The scripts, re-run.** `python -I -B -X utf8 scripts\route_b_counter.py` (21:36 PST): exit 0, ALL CHECKS PASS, its output byte-identical to the stored `scripts\route_b_counter_output.txt` (sha256 `55549eaa…2dc1`; script `334ddaec…f2c6`, unchanged; a copy of this run's output in `TR\reviews\FIX-HOLD-P_work\route_b_counter_rerun_output.txt`). No line was added to it: C723-3 and C723-4 are carried by the check's script lines B, C0, C3 and E, and C723-5, C723-6 by `delta_class_qd_set_hadd` and `kept_iff`. The check's `r723_check.py`, run again (21:36 to 21:39 PST): exit 0, ALL CHECKS PASS, its output byte-identical to `r723_check_output.txt` (`56c5b11e…9a4b`), stored as `TR\reviews\FIX-HOLD-P_work\r723_check_rerun_output.txt`. The card's statements compiled again (21:32 PST): `LEAN\patterns_codex2\fix_hold_p\FixR723.lean` (the checker's file, only its namespace and its header comment changed), `lake env lean` from `LEAN\patterns`: eight theorems, each on `propext`, `Classical.choice`, `Quot.sound` only; no `sorry`; no warning (output `FixR723_compile_output.txt` beside it). `GR\project\tools\check_words.py` after the fixes: see the state line.
