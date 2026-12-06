STATE (Sat 5 Dec 2026, 13:06 PST, by `date`): COMPLETE. check_words 0 in our own sentences; check_numbers APPROX 0, CHOICE 0, VALUE 0 (section 13). Lean copied and compiled (exit 0; seven axiom lines, the three standard axioms only). Scripts `scripts_edge\ce1_algebra.py` (40 lines, all True) and `ce2_quotes.py` (14 of 14 of the derivation's quotations found word for word) run with `python -I -B -X utf8`. Verdicts: 7 theorems (AGREE 4, AGREE AFTER CORRECTION 3); 6 answers (AGREE AFTER CORRECTION 5, DOES NOT AGREE 1: answer 6, its sentence on the ruler). Three alarms (section 10).

# CHECK-EDGE-CLOCK: the independent check of EDGE-CLOCK

Checker: a Claude agent, independent of the deriver, on `TR\specs\CHECK-EDGE-CLOCK_MESSAGE.md`. Read first, in full: `GR\specs\COMMON_RULES.md`, `RL\PROOF_GATE.md`, `RL\PREMISE_RULE.md`, `RL\GR_PROMPT.md`, `RL\PHYSICS_IRON_MAN_PROTOCOL.md`, `RL\PHYSICS_FRAMING.md`. Then the derivation `TR\docs\cosmo-closure\derive\EDGE_CLOCK.md`, its brief `TR\specs\EDGE-CLOCK_MESSAGE.md`, the Lean `EdgeClock.lean` and its output; the sources: `GR\doc6\derive\BOUNDARY_DERIVATION.md` (whole, with the author's answers of 16:21 to 16:29), `PART_B_CLOSURE.md`, `CHECK-COSMO-CLOSURE.md`, `CODEX_REPLY_02.md` (results A to E, `native_clock`), `CHECK-PAST-ZERO-2.md` (whole), `GR\doc10\derive\BEYOND_GENERAL.md` (sections 0 to 4 and 8), `Proofs\General\Circumstances.lean` (`obsClock`, `fdrBetween`, `fdrRequired`, the headline's docstring), `Proofs\General\Merge.lean` (header). The author's messages, each read whole in CW: msg_139, msg_182, msg_317, msg_611, msg_657, msg_969, msg_1119, msg_1240, msg_1243, msg_1397, msg_1404, msg_1405, msg_1406, msg_1407; W-0051 in `ROOT_HINTS_v0.1.md` (line 749). Nothing here is set beside Einstein's equations. Paper 1 is not used. No Downloads folder was opened or listed. No git command was run. Nothing was written outside this file, `scripts_edge\` and my own Lean folder `LEAN\patterns_codex2\check_edge_clock\`.

---

## 0. The result

- **Compilation.** My copy (same sha256 as the deriver's) compiles with `lake env lean check_edge_clock/EdgeClock.lean`: exit 0, about 16 s, no warning; seven `#print axioms` lines, each `[propext, Classical.choice, Quot.sound]`. No `sorry`, `admit`, `axiom` declaration or `opaque` in the file (searched). The project manager's compile is reproduced.
- **Theorems (7):** AGREE: `beyond_iff`, `sameEdge_iff`, `epsOwn_eq_iff`, `depth_on_own_clock`. AGREE AFTER CORRECTION: `clock_map` (its docstring is narrower than its statement), `free_family_edges` (conjunct (J) is empty; "one edge" in (Tm)), `own_depth_reading` (one light time per observer; (O3)'s directions).
- **Answers (6):** 1 to 5 AGREE AFTER CORRECTION; 6 DOES NOT AGREE in its third bullet ("A ruler changes the distance to the edge, not where the edge is"), with the step: under P-ID the edge holds the rods (section 7, answer 6).
- **Empty derivation:** `free_family_edges` (J) restates its hypothesis `hfam`. Five more conjuncts carry their content only through a definition (section 4).
- **Prose only:** the placing of Document 6's class into (O5) (answer 4); the reading of msg_182 (answer 3); the merge table's completeness, M4's limit and the deciding observation (answer 5); "questions 2 to 5 do not change" and the GAPs (answer 6); the strict "they differ" of (L) (answer 1).
- **Stronger than the mathematics shows, in the derivation:** answer 3's headline without D8; answer 6's ruler sentence; "questions 2 to 5 do not change" for M2; "every merge reading drops D8" without P6; P13's label. **Weaker than the mathematics shows:** answer 5's exclusion holds for every assignment of floors, not only for every clock of T_H, so it does not rest on ε = ħ/T_H at all; answer 4's branch (c) carries a second requirement on the arrangement that the derivation does not state.
- **Alarms** (section 10): (1) answer 3 against msg_182 read as an applied push, with msg_969; (2) the ruler sentence against msg_1406: the two describe different quantities; (3) section 8.4's D9 edge at a positive clock rate beside msg_1407 (A): the derivation's "edge" is not the surface the author's msg_1406 and msg_1407 speak of.

---

## 1. Compilation

| Check | Result |
|---|---|
| copy | `LEAN\patterns_codex2\check_edge_clock\EdgeClock.lean`, sha256 cf28417f4256dc1eba39026dbfbfbb66a5c35ddcf832b4c21b942f881f1d6dda (= `patterns_codex2\edge_clock\EdgeClock.lean`) |
| `lake env lean check_edge_clock/EdgeClock.lean`, from `patterns_codex2` | exit 0, no warning; output in `check_edge_clock\compile_output.txt` |
| axioms | `beyond_iff`, `sameEdge_iff`, `epsOwn_eq_iff`, `clock_map`, `depth_on_own_clock`, `free_family_edges`, `own_depth_reading`: each `[propext, Classical.choice, Quot.sound]` |
| `sorry`, `admit`, `axiom`, `opaque`, `native_decide` | none |
| members of each class | every theorem's hypotheses are met by an `example` or are met trivially (any positive numbers): (X) by the `Bool` pair, (D) by the constant path, the family by its `example` with members at places of different clock rate, (O5) by a sequence of light times without bound. No class is empty. The examples carry no physics |

---

## 2. Premise table and law list, audited first

| # | Premise (derivation's label) | Finding |
|---|---|---|
| P1 | D9 (DERIVED in Document 6 given D8) | agrees |
| P2 | D8 (HINT, msg_151, msg_139, msg_175 item 8; D3 DEFINITION; msg_1241) | agrees (BOUNDARY_DERIVATION D8, P9, and the answers of 16:21) |
| P3 | ε = ħ/T_H (HINT, msg_317, W-0051) | agrees; both quotations found. Answer 5 does not need it (section 7) |
| P4 | ħ one number in every frame (HINT, msg_139) | agrees: The author (17 November 2026, msg_139): "It's what the math says. Planck's constant stays the same in every frame" |
| P5 | P-ID (UNTRACED, the project manager's) | agrees; add "HINT-supported" with the hints PART_B 3.1 and CHECK-COSMO-CLOSURE B2 (c) list (W-0051, msg_317, msg_318, msg_179, W-0047, msg_1368, msg_1381); none states the equation |
| P6 | the share σ·c/φ (DERIVED in 6.6 (I4) (ii), the boost IMPORT reduced) | agrees; recomputed: σ·c_P/φ_P = (f_O/f_P)·D_P/D_O with D = γ(1 − u·n/C) |
| P7 | φ = f/γ (M-4, IMPORT reduced) | agrees |
| P8 | A3.2 for durations at each moment (DEFINITION; STUB-AT-ONCE-1) | agrees |
| P9 | the depth converts every duration with P's clock rate at arrival (DEFINITION, the brief's) | agrees; it is what makes (P) cancel (section 7, answer 1) |
| P10 | γf = e for members (DERIVED for still arrangements) | add: on special relativity at a place (IMPORT reduced, L2), as CHECK-PAST-ZERO-2 row 4 has it |
| P11 | each member's own clock reads T (DERIVED, `native_clock`) | agrees (recomputed, ce1 A10) |
| P12 | dT = e·dt_A at a fixed place (DERIVED, BEYOND T4.1) | add its class: A's time a symmetry of the description (BEYOND 1, ξ_A; HZ); not on file for an arrangement that changes (CHECK-PAST-ZERO-2, audit T3.2) |
| P13 | T_H read on the shared time: HINT for free observers (msg_611, msg_1397); UNTRACED for platforms | **label stated too strongly.** msg_611 answers in whose time changes are at once; msg_1397 answers that a free observer reads the amount against the shared time. Neither names the time on which T_H is read. Exact text: "T_H read on the shared time: UNTRACED for free observers and for observers on platforms; HINT-supported for free observers (msg_611 on the moment, msg_1397 on the amount); PART_B's P-T: NOT ON FILE" |
| P14 | f → 1 at infinite distance (DEFINITION) | agrees |
| P15 | rods bounded below; F ≤ M (HYPOTHESIS) | agrees; "rods bounded below" is a sufficient form of the hypothesis section 6 uses (the rods' length of every path from the edge set to P has no bound) |
| P16 | the relay (DERIVED, Document 10 T6.1) | agrees |
| P17 | mathematics | agrees |
| missing | **SA-5, light at C on each observer's own instruments (IMPORT)** | τ = ∫dℓ/(C·F) rests on it (Document 6 D7 labels it so; CHECK-COSMO-CLOSURE found the same gap in PART_B). It enters (D), (L), (B), every τ, answers 1, 2, 4 |
| missing | **a light path from P's edge reaches P** | existence between given places is not on file (Document 6, P17). It enters every τ_P of answer 4 |
| missing | **one light time per observer** (`τ : ι → ℝ`) | the depth of an edge as one number; for an arbitrary distribution the light times from the places of one edge differ (section 7, answer 4). HYPOTHESIS of the reading of `own_depth_reading` |
| missing | **"the edge" is D9's registration edge** | the derivation's own definition (section 1), and the right object for its brief and for PART_B's candidate. It is not the surface msg_1406 and msg_1407 call the causal boundary (alarm 3) |

**Law list.** (1) D8: HINT, on the law list: agrees. (2) Special relativity at a place: IMPORT reduced: agrees; add that P10 rests on it. (3) P-ID: UNTRACED: agrees. (4) P13: UNTRACED, for free observers too (above). Missing: **SA-5** (IMPORT), for every light time. ε = ħ/T_H is a law-like anchor (HINT); it is in the premise table and should stand in the law list beside D8.

**"Unreviewed laws and imports each result rests on."** The derivation writes "none" for `clock_map`, `beyond_iff`, `sameEdge_iff`, `epsOwn_eq_iff`. Exact text: "None as mathematics. The definitions `share` (P6: the boost, IMPORT reduced) and `epsOwn` (P3, HINT; P8) are inside each; their reading as edges rests on D8 (HINT, on the law list), D9 and P6." And for `depth_on_own_clock` and `own_depth_reading`, add SA-5 (IMPORT).

---

## 3. Verdicts on the seven theorems (each read from its statement)

| Theorem | What the statement says | Verdict | Notes |
|---|---|---|---|
| `beyond_iff` | for φ, T > 0: Ecap·(σc/φ) ≤ ħ/(φT) ⟺ Ecap·σ·c·T ≤ ħ | AGREE | φ cancels (ce1 B1) |
| `sameEdge_iff` | for ħ, Ecap, φ, T > 0: the conditions agree for every σ, c > 0 ⟺ T_i = T_j | AGREE | a real step (σ chosen to test). `SameEdge` compares observers i and j at a shared direction factor c: it is the same condition on (σ, c), not the same set of places for observers whose direction factors differ (section 7, answers 2, 3) |
| `epsOwn_eq_iff` | ħ/(φ_iT_i) = ħ/(φ_jT_j) ⟺ φ_iT_i = φ_jT_j | AGREE | division |
| `clock_map` | for every index set, every φ, TA > 0: (E), (S), (D8), (X), (I), (K) as the docstring lists | AGREE AFTER CORRECTION | The statement is right. The docstring's "whatever clock reads T_H" is narrower than the statement: every positive floor ε_i is `epsOwn ħ φ_i (ħ/(φ_i ε_i))` (ce1 B3), so the theorem covers every assignment of own floors. Exact text to add: "Since every positive floor ε_i is ħ/(φ_i·TA_i) with TA_i = ħ/(φ_i·ε_i), (S), (X) and (I) hold for every assignment of own floors, whatever fixes them; they do not use ε = ħ/T_H." |
| `depth_on_own_clock` | (D) ∫(φ/F)(ℓ′/C) = φ∫ℓ′/(CF), every F, ℓ′, a, b; (P) the cancellation; (R) the finite sum and the telescoping product; (L) the identity and the inequality where 0 < F ≤ φ, ℓ′ ≥ 0; (B) ∫ℓ′/(CM) ≤ ∫ℓ′/(CF) where 0 < F ≤ M | AGREE | (D) is linearity, (P) one φ against one φ: both carry content only through the definitions P9 and P6. (R) restates T6.1's telescoping (G2: called, restated for Mathlib only). (L)'s inequality is not strict; the report's "they differ" is prose (section 7, answer 1). F at any moment at each place: the statement holds for every F, so for the moment-by-moment values (msg_1406) |
| `free_family_edges` | for every index set with γ_i f_i = e: (J), (φ), (I), (M), (I0), (v), (sh), the round trip, (Tm), (Tp) | AGREE AFTER CORRECTION | **(J) is empty**: its hypothesis `hfam` (γ_i·f_i = e for every i) is the statement J = 0 between every two; the proof is `rw [hfam i, hfam j, sub_self]`. Every other conjunct is a real step, recomputed (ce1 A1 to A9, B11 to B14). Exact text for the docstring: "(J) restates `hfam`: one energy factor e for every member is J = 0 between every two. Its content is P10 (BRIDGE C2), not this conjunct." And in (Tm): "two members have one edge" becomes "two members have one condition (`SameEdge`, for every sender factor and direction factor)" |
| `own_depth_reading` | for every index set, every φ, τ > 0, with TA := τ: (O1) to (O5) | AGREE AFTER CORRECTION | The statement is right ((O4) and (O5) recomputed: ce1 C5 to C7). Docstring points (a) and (b). (a) `τ : ι → ℝ` is one light time per observer; exact text: "τ_i, the light time from i's edge to i's place, taken as one number for each observer: the depth of an edge as one number, a HYPOTHESIS of this reading for an arbitrary distribution, in which the light times from the places of one edge differ." (b) (O3)'s "(for every two observers at one place in relative motion, whose light paths are one)": exact text: "(for two observers at one place in relative motion, whose light paths are one, for arrivals across both motions, where both direction factors are 1)"; the report's M3 already says this |

---

## 4. Every empty derivation, and the steps that hold only through a definition

| Where | What | Kind |
|---|---|---|
| `free_family_edges` (J) | the hypothesis `hfam` restated | **empty** |
| `clock_map` (D8), read in answer 1 as "the mathematics fixes it: T_H is one number on every observer's own clock" | D8 (one own floor) rewritten through the definition ε := ħ/(own reading of T_H) with one ħ: the conclusion is the premise in other symbols | definitional restatement; not empty as Lean (it is an equivalence with no hypothesis), empty as a physics result |
| `depth_on_own_clock` (D) | T_PB = φ·τ_A: linearity of the integral on the brief's definition of the depth (P9) | definitional |
| `depth_on_own_clock` (P), `own_depth_reading` (O2) | P's clock rate cancels because the depth multiplies by the same φ the share divides by (P9 with P6) | definitional; with the depth's other convention it does not cancel (section 7, answer 1) |
| `free_family_edges` (Tm), first conjunct | one own floor ħ/TK for every member: by construction of the reading (own reading ρ·TK with ρ = 1) | definitional (the second conjunct, the edges, is a real step) |
| `own_depth_reading` (O1) | `clock_map` (E) with TA := τ | substitution |

Not empty: `sameEdge_iff`; `clock_map` (S), (X), (I), (K); `free_family_edges` (φ), (I), (M), (I0), (v), (sh), the round trip, (Tm) second conjunct, (Tp); `own_depth_reading` (O3), (O4), (O5); `depth_on_own_clock` (L), (B).

---

## 5. What each answer rests on: Lean, prose, or both

| Answer | Claim | Rests on |
|---|---|---|
| 1 | D9 holds no clock; φ cancels | both: Lean `beyond_iff`, `clock_map` (E); prose: that `Beyond` and `share` are D9 and 6.6 (I4) (ii) |
| 1 | T_H one number on every own clock | both: Lean `clock_map` (D8), (K); prose: D8, msg_139, P3 (a definitional restatement, section 4) |
| 1 | P-ID is a separate premise, UNTRACED | prose (label) |
| 1 | T_PB = φ_P·τ_A, every path, rods, moments | both: Lean (D); prose: P9, SA-5 (missing) |
| 1 | φ cancels in E_cap·s·T | Lean (P), (O2) (definitional) |
| 1 | (L) depth against distance; "along a light path from P's edge they differ" | Lean for the identity and the non-strict inequality; **prose only** for "they differ" |
| 1 | (R) the relay | Lean (trivial algebra) + prose (T6.1) |
| 2 | the same edge for a zero integral | both: Lean `clock_map` (I); prose: Document 6 (I1), D8 |
| 2 | equal depths ⟺ equal light times; "the arrangement decides" | Lean (O4) second conjunct; **prose only** for "the arrangement decides" |
| 3 | J = 0, φ = f²/e, I = 2W, (M), (I0), (v), (sh), round trip | Lean `free_family_edges` ((J) empty) |
| 3 | one floor ⟹ different edges; one edge ⟹ different floors | Lean (Tm), `clock_map` (X), (I) |
| 3 | the reading of msg_182; "a body riding with i reaches them later with no push" | **prose only** (on file: γf the same along a free path, P10; claim D for the members' paths) |
| 3 | T6.2's Γ is J, not the share | prose; Lean (sh) for the share |
| 4 | one ε ⟺ φ·τ one number; the ratio form | Lean (O4) |
| 4 | no one T_H and floors → 0 for φ ≥ m, τ without bound | Lean (O5), (B) |
| 4 | "every arrangement of Document 6's class with an edge, for observers receding toward infinite distance" | **prose only**: the bounded edge set, the rods hypothesis, F ≤ M, the existence of a light path |
| 4 | three branches | prose (logic on the Lean) |
| 5 | one edge and one own floor exclude each other | Lean `clock_map` (X), (S) |
| 5 | M1, M2, M3 | Lean (K), (Tp), (O3) |
| 5 | M4 | Lean (O5) for the floors; **prose only** for "the edges go to the zero kind" (Document 6 D6, D12) |
| 5 | M5 | `Merge.lean` (M1), (M2), on file, not in this file |
| 5 | completeness of the list; the deciding observation | **prose only** |
| 6 | moment-by-moment depth | Lean (D) with F any function |
| 6 | "questions 2 to 5 do not change"; the five GAPs; the ruler sentence | **prose only** (the ruler sentence also cites `beyond_iff`, which does not carry it: section 7, answer 6) |

Seven theorems, three of them steps; the four main theorems carry questions 1 to 5. Question 6 (msg_1406) has no theorem of its own beyond (D) holding for every F.

**Per answer, in one line.** Answer 1: both. Answer 2: both. Answer 3: both (Lean for the algebra and the edges; prose only for the reading of msg_182). Answer 4: both (prose only for the placing of Document 6's class). Answer 5: both (prose only for the list's completeness, M4's zero kind and the observation). Answer 6: prose, with (D) the only Lean; its ruler sentence cites `beyond_iff`, which does not carry it.

---

## 6. The central algebra, recomputed (`scripts_edge\ce1_algebra.py`, exact, every line True)

- **J = 0 and I = 2W between members** (A1, A3); ln γ_j − ln γ_i = −W (A4); I = 0 only at f_i = f_j (A5); β² = 1 − f²/e² (A6).
- **A member's clock rate f/γ = f²/e** (A2), and the same from the family's line element itself, independently of M-4: along a member dτ = dT (A10); at a fixed place dτ_p² = F·dT² (A11); along a member dt_s = dT/F (A12); with dt_s = e·dt_A, dτ/dt_A = e·F = f²/e (A13); γ between the member and the platform at its place, −g(u_p, u_m)/C², is 1/√F = e/f (A14).
- **The share between members** (f_i/f_j)²·(c_r/c_s) (A7); the round trip c_r·c_r′/(c_s·c_s′) (A8), equal to 1 exactly when the two velocities have equal components along the line (A9).
- **The separation of the members' edges under one floor**: with T_H on T, every member's own floor is ħ/TK (B11) and its TA is TK·e/f² (B12); for a sender on a platform the edge levels are clock surfaces with ln f differing by **2W = I** between members (B14), against W between observers on platforms under D8 (B15). With T_H on T read by platforms, TA = TK/e for every platform (B13): one edge.
- **φ·τ in question 4 and the limit**: one floor ⟺ τ_j/τ_i = φ_i/φ_j (C5); ħ/(m·τ) → 0 (C6); m·ℓ/(C·M) → ∞ as the rods' length grows (C7).
- **The exclusion of answer 5**: one TA and one φ·TA give one φ (B2); for any floors, D9 is E_cap·σ·c ≤ ε·φ (B4), so one edge and one floor give one φ (B5), and every floor is an `epsOwn` (B3).
- **Under any merge the own floors are in inverse proportion to the clock rates**: ε_i/ε_j = φ_j/φ_i (B6); the observer moving across a platform holds γ times the platform's floor (B7).
- **Other checks**: (K)'s rates (B8 to B10); one TA with different direction factors gives different thresholds (B16); (P) (C1) and the other convention of the depth (C2); (L) and (B) integrands (C3, C4); under P-ID other rods move the edge (C8); the pointwise set holds the places near P (C9).

---

## 7. Verdicts on the six answers

### Answer 1. AGREE AFTER CORRECTION

Carried: D9 holds no clock (`beyond_iff`); with D8, msg_139 and P3, T_H is one number on every own clock (`clock_map` (D8), (K)); P-ID is a further premise; T_PB = φ_P·τ_A for every path, rods and moments; φ cancels in the product. Corrections:
- (a) Section 0 item 1, "the mathematics fixes it": exact text: "D8, with ε = ħ/T_H read in each observer's own units (msg_317, W-0051) and ħ one number in every frame (msg_139), fixes it: T_H is one number on every observer's own clock (`clock_map` (D8), (K) with ρ = 1). This is D8 rewritten through the definition of the floor; it adds nothing to D8."
- (b) (P): exact text to add: "(P) holds because the depth converts every duration with P's clock rate at arrival, the rate by which the share divides (P9 with P6). With the depth taken as P's own time elapsed over the light's travel, s·depth = σ·c·τ_A·φ̄/φ_P(arrival), φ̄ the mean of P's clock rate over the travel, and P's clock rate cancels only where φ̄ equals its value at arrival (ce1 C2)." This joins section 8's "depth's own convention".
- (c) Sections 3 and 6, "P's edge is {σ·c·τ_A ≤ ħ/E_cap}" and "the self-consistent set E_cap·σ·c·τ_A ≤ ħ (O2)": exact text: "P's edge is {x : E_cap·σ(x)·c·τ_P ≤ ħ}, with τ_P one number, the light time from that edge to P (self-consistent). Read pointwise, with the light time τ_A(x) of each sender, the set {E_cap·σ·c·τ_A(x) ≤ ħ} also holds every place near P, where τ_A(x) is small (ce1 C9; the near root of PART_B 3.3 and CHECK-COSMO-CLOSURE B3a)."
- (d) (L), "Along a light path from P's edge ... they differ. [PROVED]": exact text: "[the identity and the non-strict inequality: Lean (L). That they differ: F < φ on a part of the path of positive rods' length, which holds near P's edge, where F = (ε/E_cap)·f_P < f_P for P on a platform, by the continuity of f; prose]".
- (e) Add SA-5 (IMPORT) to the premises of T_PB and τ_A.

### Answer 2. AGREE AFTER CORRECTION

Carried for observers on platforms. For observers in motion, "the same edge" (`clock_map` (I)) is one condition on (σ, c): `SameEdge` sets the same direction factor c for observers i and j. Observers with equal φ and equal TA but different direction factors for a sender have different thresholds for it (ce1 B16; Document 6, (I4) (ii), (iii): the edge ahead and the edge behind differ). Exact text to add to section 4's first bullet: "For observers in motion this is one condition for every sender factor and every direction factor; as a set of places it is one only where their direction factors agree for each sender: for observers on platforms always, for observers in motion for arrivals across both motions."

### Answer 3. AGREE AFTER CORRECTION

The mathematics is right (section 6). Corrections:
- (a) The headline states without its hypothesis what (Tm) and (I) carry only with one own floor among the members. Exact text for section 0 item 3 and section 5's "Do they share an edge?": "Members at places of different clock rate cannot have both one edge and one own floor (`clock_map` (X)). With one own floor among them (D8, or T_H read on T), they do not share an edge; their edge levels differ by I = 2W in ln f, twice the separation of observers on platforms. Members at places of equal clock rate hold one condition, which is one set of places only where their direction factors agree for each sender."
- (b) P13's label (section 2).
- (c) (J) is empty (section 4).
- (d) Section 10 item 1 ("Not an alarm against his words") and the last line of section 10 ("No result here reads against msg_182"): replaced by alarm 1 below.
- (e) The note on T6.2 is right: T6.2's Γ = e_{k−1}/e_k is exp(−J), and the share between members is (sh).

### Answer 4. AGREE AFTER CORRECTION

The condition, its ratio form, (O5) and the three branches are carried. Corrections:
- (a) **A requirement the derivation does not state** (weaker than the mathematics shows). In `own_depth_reading` the light time τ_i is a single number for each observer i. For an arbitrary distribution, with D8, P's edge is a clock surface {f = (ε/E_cap)·f_P}; the light times from its places to P differ unless the arrangement makes them equal. Exact text to add to section 6: "With P-ID, T_H is one number for observer P only if the light time from every place of P's edge to P is one number, or if P-ID names which of those light times is the depth (the least, the greatest, along a named direction). For an arbitrary distribution neither is on file. Branch (c) therefore carries two requirements on the arrangement: this one, for every observer singly, and φ_i·τ_i one number across observers." (O5)'s conclusion survives every such choice: each light time is at least ℓ/(C·M), with ℓ the least rods' length from the edge to P.
- (b) Add to the premises of section 6: a light path from P's edge reaches P (Document 6 P17: not on file); SA-5 (IMPORT).

### Answer 5. AGREE AFTER CORRECTION

The exclusion and the merge readings are carried. Corrections:
- (a) **Weaker than the mathematics shows.** "whichever clock reads T_H": exact text: "whatever fixes the floors. Every positive floor ε_i is ħ/(φ_i·TA_i) with TA_i = ħ/(φ_i·ε_i), so `clock_map` (X) holds for every assignment of own floors and does not use ε = ħ/T_H (ce1 B3 to B5). For D9's edge the merge condition is ε_i·φ_i one number: the floor one number in A's units."
- (b) **Stated more strongly than (X) carries.** "Every merge reading carries the premise that ε is not one number in every observer's own units (it drops D8)": exact text: "With the share's form (P6) kept, every merge reading drops D8." One reading outside the list gives every observer one edge with the words of D8 kept: the arriving energy read without the receiver's clock rate (A3.2 at arrival dropped). Then D9 is E_cap·σ·c ≤ ε for every observer. Add as **M6**: "Who: every observer. Premise that carries the merge: the energy a quantum brings is not converted into the receiver's units by its clock rate; one number carried from A to every observer, which holds exactly where f = 1 (`conservedOn_fixed_iff`; GR_PROMPT section 2). Label: the comparison side's one fixed number, not on our side (A3.2)."
- (c) Section 0 item 5, M3: add "for arrivals across the motion", as the table has it.
- (d) The deciding observation: "in proportion to their clock rates in A's units (f_P/f_Q between platforms; γ between the platform and the observer moving across it)": exact text: "in inverse proportion to their clock rates in A's units: ε_P/ε_Q = f_Q/f_P between observers on platforms; the observer moving across a platform holds γ times the platform's floor (ce1 B6, B7)."
- (e) The observation's second form, "the largest redshift factor E_cap/ε at which it registers anything", is not a raw observation: it needs the sender's own energy at sending and E_cap (not fixed: STOP 2). The first form is raw in kind (section 11).

### Answer 6 (msg_1406). DOES NOT AGREE (its third bullet), with the step; bullets 1 and 2 AGREE AFTER CORRECTION

- **Bullet 3, the step.** "D9's condition holds no length: no ruler changes where the edge is (`beyond_iff`)." `beyond_iff` holds T as a given number. Under P-ID, T = τ, and `own_depth_reading` (O1) with `depth_on_own_clock` (D) puts the edge at E_cap·σ·c·τ ≤ ħ with τ = ∫dℓ/(C·F): the rods' length element along the light's path enters where the edge is; other rods, dℓ → λ·dℓ, move the threshold unless λ = 1 (ce1 C8). Moment by moment, σ depends on the moments at which the light passes each place, which the light time, and so the rods, sets (GAP-2, GAP-4). So the sentence holds for D9 with ε one number at one moment of a still arrangement, and not under P-ID, the reading the derivation studies. Exact text for section 8 item 2 (and for the brief's summary line of answer 6): "For D9's edge with D8 (ε one number) at one moment of an arrangement every part of which is still, the condition holds no length: there a ruler changes the distance to the edge, not where the edge is. Under P-ID the edge is E_cap·σ·c·τ ≤ ħ with τ = ∫dℓ/(C·F) (`own_depth_reading` (O1) with `depth_on_own_clock` (D)): the rods along the light's path enter where the edge is. Moment by moment, σ depends on when the light passes each place (GAP-2, GAP-4); whether a ruler moves the edge there is not yet understood."
- **Bullet 1**, "Questions 2 to 5 do not change": exact text: "The conclusions that rest on `clock_map` and `own_depth_reading` do not change: they hold for every value of σ and τ. Two parts of question 3 rest on the still class and are not shown moment by moment: φ = f²/e and I = 2W (P10; GAP-5 says so), and M2 with (Tp), which also needs dT = e·dt_A at every fixed place (P12: A's time a symmetry of the description; BEYOND section 1 and T4.1; CHECK-PAST-ZERO-2, audit T3.2)."
- **Bullet 2**, the five GAPs: each stands at its sources (STUB-AT-ONCE-2 and -5, NU-1, PATHS and claim D with HP, CHECK-PAST-ZERO-2 s2 and T3.2). "The depth's own convention" is a sixth need not on file: name it **GAP-6**, with (b) of answer 1.
- **Section 1 and section 10 item 4.** Section 1 quotes msg_1406 without its sentences "With conservation laws, I think the curvature was 0 at the edge, and at t=infinity." and "One way is furvature and f dot dr, the other way is overlaps, and what we're describing.", and does not quote msg_1407. The author (5 December 2026, msg_1407): "yes to both questions above". Its question (B) read: "the boundary comes out the same whichever route is taken (curvature plus f dot dr, or overlaps), and it is set by the same condition in each observer's own units; not that every observer gets the same distance (that would be the merge). Right?" So section 10 item 4's "Reported, not decided: his sentence does not say which of the two he means" is settled: exact text: "msg_1407 (B) settles which: the same condition in each observer's own units, never one distance for every observer. D9's condition meets that clause (one κ, Document 6 D10). The same boundary by the route of overlaps is not computed here (OVERLAP-EDGE)."

---

## 8. I and J, and msg_182 (the brief's point 4)

**The definitions** (`Circumstances.lean`, read in the statement and its conjunct (ii)). I(O, O′) = ln f_{O′} − ln f_O with f_O = f/γ (`fdrBetween`): the integral of f · dr between the places minus ∫P/En, the change of motion entering with the opposite sign. J(O, O′) = ln(γ′f′) − ln(γf) (`fdrRequired`): their sum, "the energy required", the author's words of msg_657. There P = dE, the change of the energy that the observers on platforms read, is the DEFINITION of the net force's work.

**Does moving from one member's account to another's need a change of motion? Derived.**
- Member i is at x_i with γ_i = e/f_i (P10); member j at x_j with γ_j = e/f_j. A body at rest with member i must end at rest with member j, so its speed relative to the platforms goes from β_i to β_j, with ln γ_j − ln γ_i = −W (ce1 A4). **A change of the motion read on the platforms is needed exactly when f_i ≠ f_j.**
- Along a free path γf is the same (P10; Document 6 D2). A body that leaves member i with no push keeps γf = e, so at every place it reaches its speed relative to the platform there is the family's speed there; it starts with member i's place and velocity, so it follows member i's own path (claim D). So every member j whose place lies on member i's own path, ahead of it, is reached with j's velocity **by free motion alone: no push, J = 0, while I = 2W ≠ 0.**
- A member j off that path, or behind it, is reached only with pushes that turn or reverse the velocity. Over the whole trip they supply no net energy (J = 0): a push that only turns a motion does no work (Circumstances (vii); CHECK-C1 D4 to D6). For the trip back along a path, the reversal of a free path is a free path, R, HINT (msg_1243).

**Which corresponds to msg_182.** The author (19 November 2026, msg_182): "Two frames of reference are different if you need to apply a net force (accelerate or overcome gravity) to get from one to the other."
- **Read as an applied push (R1):** neither definition is the test. J = 0 between every two members, those that need a turning push and those that need none; I ≠ 0 between members joined by free motion with no push. Under R1, members on one own path are not different frames.
- **Read as any change of the motion read on the platforms ("accelerate") or of depth ("overcome gravity") (R2):** this is I. With the DEFINITION of the net force's work on file (P = dE read on the platforms), a free fall from member i to member j has ∫P/En = ln(γ_j/γ_i) = −W ≠ 0. Under R2, members at places of different clock rate are different frames.
- J is msg_657's "the energy required to go from one frame of reference to another". D9's edge follows I (the share divides by φ = f/γ). The mathematics does not decide which of R1 and R2 msg_182 names; the derivation says so, rightly.

---

## 9. Strength, both ways

**Stated more strongly than proved, in the derivation:**
1. Answer 3's headline "They do not share an edge" without D8 (section 7, 3 (a)).
2. "two members have one edge exactly when the clock rates at their places agree" (Tm), read as sets of places: one condition, not one set, for members whose direction factors differ (B16).
3. Answer 6's ruler sentence (section 7, 6).
4. "The answers to questions 2 to 5 do not change", for M2 and (Tp).
5. "Every merge reading ... drops D8", without "with P6 kept" (M6).
6. P13's label "HINT for free observers".
7. "the mathematics fixes it" (answer 1): D8 restated.
8. (L)'s "they differ ... [PROVED]": the strict part is prose.
9. "in proportion to their clock rates" in the deciding observation: the inverse.

**Weaker than the mathematics shows (no watering down: item 9 of the physics instructions):**
1. Answer 5: the exclusion holds for every assignment of own floors; it does not rest on ε = ħ/T_H (P3) or on any clock of T_H. Premise of general relativity the narrower wording leaves standing: that the floor is fixed through one time number. The mathematics needs none.
2. Answer 4: branch (c) needs, besides φ·τ the same for every observer, a single light time from every place of each observer's own edge (section 7, 4 (a)).
3. Nothing in the derivation is called "not derived", "open" or "not shown" where a source on file derives it: the GAPs name exact statements not on file, and I found each so at its source.

---

## 10. The alarms, each with its premises first

### Alarm 1. Answer 3 against msg_182, msg_1119 and msg_1404

**Premises of the result** (members at places of different clock rate cannot have both one edge and one own floor; with one floor, different edges): P1 D9 (DERIVED given D8); P2 D8 (HINT, on the law list, unreviewed); P6 the share's form (DERIVED, the boost IMPORT reduced); P7 φ = f/γ (M-4, IMPORT reduced); P10 γf = e (DERIVED for still arrangements, on special relativity at a place, IMPORT reduced); P11 `native_clock` (DERIVED); for (Tm) also the reading of T_H on T (UNTRACED, P13 corrected).

**As mathematics:** carried (section 6).

**With or against the author's words, quoted from CW:**
- The author (3 December 2026, msg_1119): "The general rule is that if a net force is required to move from one frame of reference to another, then they have different event horizons." It runs one way: a net force needed gives different boundaries. Answer 3 reads **with** it under R2, and is not against it under R1 (msg_1119 does not say that observers needing no net force share one).
- The author (19 November 2026, msg_182): "Two frames of reference are different if you need to apply a net force (accelerate or overcome gravity) to get from one to the other." Under R2 answer 3 reads **with** it. Under R1, members on one own free path are one frame, and D9 with D8 gives them different edges. With The author (1 December 2026, msg_969): "The causal boundary is a function of a frame of reference. If a particle's frame of reference changes, so does the causal boundary." **this reads against msg_182 with msg_969, under R1.**
- The author (5 December 2026, msg_1404): "yes, but make sure this is what the math is telling us." His yes was given to the project manager's reading on the condition that the mathematics gives it; on the premises above it does not.

**What decides nothing, and where the burden lies.** The result rests on IMPORTs (reduced: P6, P7, P10) and on D8, an unreviewed law. So it decides nothing against the hints; the conflict is reported as the hints against those premises. The premise that makes the edge follow I and not J is the receiver's own clock rate f/γ in the share (A3.2 at arrival with M-4), together with D8. If the edge followed γf, the members would share one. The derivation's "Not an alarm against his words" (section 10 item 1) is replaced by this entry.

### Alarm 2. "A ruler changes the distance to the edge, not where the edge is" (section 8) against msg_1406

The author (5 December 2026, msg_1406): "It's why the causal boundary is dependent on the curvature in the frame of reference of the viewer. This will be the ruler that measures the distance. So, different observers will have a different ruler and that will change the distance to the causual boundary."

**Every premise the sentence rests on:** D9 (DERIVED given D8); D8 with ε one number (HINT); the share σ·c/φ (P6, IMPORT reduced); D1 and B6, a length enters another observer's units with no factor across the motion (DERIVED in BRIDGE from A3.2 and SA-4); T_H a given number in the condition, that is, not P-ID; one moment of an arrangement every part of which is still (σ from D2; otherwise STUB-AT-ONCE-5); and "the edge" = D9's registration edge (the derivation's section 1).

**What "where the edge is" means in the derivation.** The set of sending places {x : E_cap·f(T,x) ≤ ε·f_P} at a moment T of the shared time (STUB-AT-ONCE-1): a clock surface, f = (ε/E_cap)·f_P in A's units, named by the clock rate of the observer on a platform at each place. On no clock (with ε a number D9 holds no time) and on no ruler. Under P-ID: {x : E_cap·σ·c·τ_P ≤ ħ}, with τ_P the light time in A's units on the rods' length element. "The distance to the edge": the rods' length of the light path (one number for every observer on a platform, D1), or C·T_PB on P's clock; (L) relates the two.

**The same quantity? No.**
- (i) The sentence is about D9's registration edge. The author's words are about "the causal boundary". After his msg_1240 ("The definition of the causual boundary is where the math breaks down."), msg_1243 ("The causal boudary of the frame of reference we're doing the calculations in.") and msg_1407 (A) (the clock rate zero there), that is the surface where the viewer's own calculation stops. On file, as the session's reading (HINT), that is the own-length surface R6.6b, where the viewer's one-number calculation has clock rate zero (BEYOND T1.5, T1.6, round class). Document 6: "The registration edge of Part D is never called the causal boundary".
- (ii) On the distance, the two agree: the distance number changes with the ruler.
- (iii) On "where": for R6.6b the viewer's own length Λ_P = 2G·𝓜_inside/(C²f_P) enters the condition itself. Where the surface lies changes from observer to observer (R6.6b (I2): no place in common when a net force is needed). That is the author's "the causal boundary is dependent on the curvature in the frame of reference of the viewer", carried there. For D9 under P-ID the rods enter where the edge is (answer 6).

**The premise that carries the difference:** which surface "the causal boundary" names. Document 6's doubt D5 and open item (2), how R6.6b and the registration edge are one statement, is the join msg_1406 points to. For D9 itself, the difference is also carried by P-ID.

**The observation that could decide:** which surface separates what an observer registers from what it does not (BEYOND section 9 (a)). For D9 the observation is each observer's floor, compared across clock rates (section 11). For R6.6b, BEYOND section 9 records that no observation is named yet that registers a difference at an own surface: not yet understood.

Not an error of the author's: his sentence is about a different quantity, and for that quantity the mathematics on file carries it.

### Alarm 3. Section 8.4 (D9's edge at a positive clock rate) beside msg_1407 (A)

The author (5 December 2026, msg_1407): "yes to both questions above". Question (A) read: "on file, what is zero at each observer's causal boundary is the clock rate (A's time reaches infinity there); the curvature goes to zero only at infinite distance and is finite at the boundary in the round case on file. Can "curvature was 0" be read as "the clock rate was 0"?"

The derivation (8.4): "D9's edge lies where f = (ε/E_cap)·f_P > 0 ... Where a clock rate reaches zero is the zero kind (Document 6, D6), which is not D9's edge while E_cap is finite."

**Premises of the positive clock rate at D9's edge:** D8 (HINT); ε > 0 (OBSERVED anchor); E_cap finite (DEFINITION, msg_1247; value NOT FIXED, STOP 2). With E_cap without bound (D12), or in the limit M4, the edge goes to the zero kind.

**What it says:** nothing in the derivation is false by this. But the "edge" of msg_1406 ("the curvature was 0 at the edge, and at t=infinity"), read by msg_1407 (A), is a surface where a clock rate is zero and A's time has no bound. On file those are Z (BEYOND T1.2, T1.3) and, in an observer's one-number calculation, its own-length surface (BEYOND T1.5, T1.6, round class). D9's registration edge is neither while E_cap is finite. So answers 1 to 5 are about the registration edge, which is what the brief and PART_B's candidate name. They carry over to msg_1406's causal boundary only through the join named in alarm 2, which is not on file. Section 8.2 and 10.4 apply the author's causal-boundary words to D9's edge; each needs the sentence: "D9's registration edge, not the causal boundary of msg_1240, msg_1243 and msg_1407 (A)." Reported, not decided.

---

## 11. Item 8 of the physics instructions: the merge readings

**Complete?** By (S) and ce1 B4, D9 gives observers one edge exactly when ε·φ is one number, the floor one number in A's units, whatever fixes ε. M1 is that class written through T_H. M2 is its member for observers on platforms. M3 is its member for observers with one light time. M4 is its limit. M5 is the same step for R6.6b. With the share's form kept, the list is complete. With the share's form dropped, M6 (section 7, answer 5 (b)) completes it.

**Each premise named?** M1 UNTRACED; M2 P13 (UNTRACED for platforms, and for free observers as corrected); M3 P-ID (UNTRACED); M4 P-ID with section 6's hypotheses; M5 on file (`Merge.lean`; P12 of that file UNTRACED for observers in motion); M6 the one fixed number carried from A (the comparison side's definition, which holds exactly where f = 1). The premise of general relativity touched: one boundary for every observer. The burden is on the premise each reading names: one floor in A's units, one time number in A's units, or one fixed number.

**Raw?** "The smallest own energy an observer registers, compared between observers at different clock rates" is raw in kind. It consists of each observer's own readings of a detector of one make and a comparison of their clock rates; its premise is detectors of one make (SA-4, DEFINITION). Under D8 it is one number; under every merge reading it is in inverse proportion to the clock rates (B6, B7). Its size, ε = ħ/T_H (W-0051 prints about 10⁻³³ eV), lies far below any detector named on file, so no such observation is on file. The second form, "the largest redshift factor E_cap/ε", is not raw: it needs the sender's own energy at sending and E_cap, whose value is not fixed. For M6 a raw observation is named: the energy a receiver reads for a quantum of a given make sent from a place of another clock rate.

---

## 12. The premise table as I find it

| # | Premise | Label as found | Where it acts |
|---|---|---|---|
| P1 | D9 | DERIVED in Document 6 given D8 | every theorem's reading |
| P2 | D8: ε one number in every observer's own units | HINT (msg_151, msg_139, msg_175 item 8), D3 DEFINITION; on the law list | Q1, Q2, Q3 (one floor), Q4 branches; not needed by (X) |
| P3 | ε = ħ/T_H | HINT (msg_317, W-0051) | Q1, Q4; **not** Q5 |
| P4 | ħ one number in every frame | HINT (msg_139) | Q1 |
| P5 | P-ID | UNTRACED, HINT-supported | (O1) to (O5), Q4, M3, M4 |
| P6 | the share σ·c/φ | DERIVED (6.6 (I4) (ii)), the boost IMPORT reduced | every theorem's reading; it makes the edge follow I |
| P7 | φ = f/γ | M-4, IMPORT reduced | Q3, Q5 |
| P8 | A3.2 for durations, at each moment | DEFINITION; STUB-AT-ONCE-1 | `epsOwn`, (D), (R) |
| P9 | the depth's convention (durations converted with P's rate at arrival) | DEFINITION (the brief's); its alternative is GAP-6 | (D), (P) |
| P10 | γf = e for members | DERIVED for still arrangements, on special relativity at a place (IMPORT reduced) | Q3 |
| P11 | each member's own clock reads T | DERIVED (`native_clock`) | (Tm) |
| P12 | dT = e·dt_A at a fixed place | DERIVED where A's time is a symmetry of the description (BEYOND T4.1; HZ); not on file for an arrangement that changes | (Tp), M2 |
| P13 | T_H read on the shared time | UNTRACED (free observers and platforms); HINT-supported for free observers (msg_611, msg_1397) | (Tm), (Tp), M2 |
| P14 | f → 1 at infinite distance | DEFINITION of A's units | Q4 |
| P15 | the rods' length from the edge to P without bound; F ≤ M | HYPOTHESIS | Q4 |
| P16 | the relay | DERIVED (T6.1) | (R) |
| P17 | integrals, logarithms, limits | mathematics | throughout |
| P18 | SA-5: light at C on each observer's own instruments | IMPORT | every τ: (D), (L), (B), Q1, Q2, Q4 |
| P19 | a light path from P's edge reaches P | not on file (Document 6 P17) | Q4 |
| P20 | one light time per observer (the depth of an edge as one number) | HYPOTHESIS (not on file for an arbitrary distribution) | `own_depth_reading`'s reading, Q2, Q4, M3 |
| P21 | "the edge" is D9's registration edge | DEFINITION of the derivation; not the causal boundary of msg_1240, msg_1243, msg_1407 (A) | all; alarms 2 and 3 |

**Unreviewed laws and imports each corrected result rests on.** Q1: D8 (HINT, unreviewed), P3 and P4 (HINT), SA-5 (IMPORT), P-ID where the depth is read as T_H (UNTRACED). Q2: D8, SA-5. Q3: D8 for the separation (not for the dichotomy), P6, P7, P10 (IMPORT reduced), P13 (UNTRACED) for (Tm) and (Tp). Q4: D8, P-ID, SA-5, P15, P19, P20. Q5: P6, P7 (IMPORT reduced); for each merge reading its own premise (section 11). Q6: as Q1 to Q5, with STUB-AT-ONCE-1, -2, -5 and NU-1 for every moment-by-moment value.

---

## 13. Checks run, and what was searched

- Lean: my copy compiled between 12:46 and 12:58 PST by `date` (one process; `lake env lean` only; never `lake build`); nothing in `edge_clock`, `overlap_edge` or `check_past_zero_3` was opened for writing.
- `scripts_edge\ce1_algebra.py` → `ce1_algebra_output.txt`: 40 lines, all True (sympy 1.14.0, exact).
- `scripts_edge\ce2_quotes.py` on the derivation → `ce2_quotes_output.txt`: 14 of 14 quoted strings of the author's found word for word in CW and ROOT_HINTS. The string from msg_611's file that section 1 shows in brackets is the session's question, as the derivation says.
- Searched, besides the files listed at the top: `Circumstances.lean` lines 60 to 145 and 290 to 418 (the definitions and conjuncts (ii), (vii)); `Merge.lean` lines 1 to 80; Document 6's answers of 16:21 to 16:29.
- `check_words.py` on this file (13:05 PST): 0 in our own sentences, 0 in Lean names, 3 in the author's quoted words (msg_1119's and msg_182's, kept as he typed them). `check_numbers.py`: APPROX 0, CHOICE 0, VALUE 0 (exit 0), after rewording the CHOICE hits, each a statement about every observer i and j, and the VALUE hit (the Lean example's numbers), with no change of content.
- `ce2_quotes.py` on this file: 12 of 14 strings found word for word; the two not found are my quotations of the derivation's own sentences on the line of msg_1407, which the tool pairs with that message.
