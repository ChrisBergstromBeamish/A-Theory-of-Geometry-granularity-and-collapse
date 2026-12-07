**State: CHECKED AND FIXED, Sunday 6 December 2026, fixed 21:55 to 22:04 PST (by `date`; FIX-HOLD-A).** THEORY_COMMON read. Checked by CHECK-HOLD-A (`reviews\CHECK-HOLD-A.md`, section 1): TC-1 and TC-2 agree; TC-3, "the register's wording is false as written" and section 8 agree after correction; none does not agree. Its five corrections R554-1 to R554-5 applied in its words, each marked [Fix R554-n] where it places it, except R554-3, whose places (`parts\p07_s5.html` line 31; `codex_draft\AttrExclusion.lean` docstrings at lines 374 to 375 and 977 to 978) are listed for the page pass and the Lean fix round and not edited; one narrowing, the check's N1 (R554-5, section 8), and none added. Section 12 lists each change, the places left as written and the candidates for the next check. The unreviewed laws and imports the results rest on are unchanged: EX-P05, M1 (UNTRACED); no IMPORT. Scripts after the fix: `third_centre_checks.py` exit 0, output byte-identical to the stored one; the check's `r554_third_centre_check.py` exit 0, 0 disagreements on 260 and 3952 cases, output equal to the check's but for its run-time line. The card's statement compiled again (`LEAN\patterns_codex2\fix_hold_a\FixR554.lean`, standard axioms only, no `sorry`). The card's gate line: re-gate: GO (CHECK-HOLD-A). `GR\project\tools\check_words.py` after the fix: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words, on this file and on the card. NEXT: the gate run again on the card; R554-3's places to the page pass and the Lean fix round.

STATE as first written (HOLD-DERIVE-A), kept as the record: (Sun 6 Dec 2026, 20:52 PST by `date`; work from 20:17): DONE, first version, not yet checked (T2 owed). THEORY_COMMON read; GR_PROMPT.md read (no conservation statement, clock rate or causal boundary is used here; read because the brief binds it). The general statement TC-1 is PROVED IN SCRATCH (`HoldDeriveA.exc_third_centre`, `LEAN\patterns_codex2\hold_derive_a\ExcThirdCentre.lean`, `lake env lean` exit 0, no `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound`). TC-2 and TC-3 are derived (mathematics) and recomputed exactly over 260 cases (`scripts_third_centre\third_centre_checks.py`). The statement on file is CORRECTED to its true form (section 7). Card: `TR\proof_cards\R554_exc_third_centre.md` (updated in place). NEXT: the independent check (T2), then the gate again. No page, SPEC, register, registry or FROZEN file changed; no `lake build`.

# DERIVE-EXC-THIRD-CENTRE: when the pair has a third centre, rotation fixes the exchange sector exactly when no total spin occurs twice in one pattern's space

Row R554 (`EXC-THIRD-CENTRE`, `docs\attr-exclusion\OPEN_PROOFS.json` row EXC15), the boundary of claim C3 of `attr-exclusion` (SPEC 3.3). Template T1 of `specs\THEORY_STEP_BRIEFS.md`, in the form of `GR-Dec 3\specs\DERIVE-RALL_MESSAGE.md`. Written by HOLD-DERIVE-A (Claude), 6 December 2026.

**Read, with the version.** `THEORY_COMMON.md` (4 Dec, sections 0 to 8) and its read-first list (`PREMISE_RULE.md` v0.3, `PROOF_GATE.md`, `PHYSICS_IRON_MAN_PROTOCOL.md`, `WORDS.md`, COMMON_RULES "Words"); `PHYSICS_RULES.md` items 7 to 14; `GR_PROMPT.md` v0.1; `specs\PRE_PROOF_GATE.md`; T1 of `THEORY_STEP_BRIEFS.md`; `docs\attr-exclusion\SPEC.md` (state 5 Dec 23:01), whole; the page's 3.3 and its toy T2 (`attr-exclusion.html`, the lines on 3.3, 2.3, 7.4); `codex_draft\AttrExclusion.lean` lines 356 to 485 (`invariant_pair_sign`); `tools\toy_recompute.py` T2; `sources\SOURCE-EXCHANGE-SIGN.md` sections 1 to 10; `reviews\GENERAL-FORMS-R545-R549.md`, whole; the gate's entry for R554 in `reviews\PRE-PROOF-GATE-W2.json` and `.md`; the register row R554. About 0.3 MB. The first paper is not used.

---

## 0. The result in brief

1. **TC-1 (general; every group, every two representations).** Let a group G act on a space E (by ρ_E) and on the one-pattern space W (by ρ_W). Suppose W holds two independent copies of E: maps ι_a, ι_b : E → W with ι ∘ ρ_E(g) = ρ_W(g) ∘ ι for every g, and maps π_a, π_b : W → E with π_a ι_a = 1, π_a ι_b = 0, π_b ι_b = 1. Suppose E ⊗ E holds a nonzero vector u unchanged by every g, with swap sign ε (T u = ε u). Then for s = +1 and s = −1 the pair wave

   w_s = (ι_a ⊗ ι_b) u + s (ι_b ⊗ ι_a) u

   is nonzero, unchanged by every g, and has swap sign s ε. **Both full-exchange signs occur among the invariant pair waves.** PROVED IN SCRATCH (section 4).
2. **TC-2 (every finite-dimensional representation W of the turns of the spin space).** Write W = ⊕_J m_J V_J. The invariant pair waves of W ⊗ W number Σ_J m_J²; of these, N₊ = Σ_{J ∈ ℕ} m_J(m_J + 1)/2 + Σ_{J ∈ ℕ + ½} m_J(m_J − 1)/2 have full-exchange sign +1 and N₋ = Σ_{J ∈ ℕ} m_J(m_J − 1)/2 + Σ_{J ∈ ℕ + ½} m_J(m_J + 1)/2 have sign −1.
3. **TC-3 (the class of the card: orbital families about a third centre).** For every j ∈ ½ℕ and every n ≥ 1 orbital families about a third centre, of degrees ℓ₁, …, ℓ_n ∈ ℕ (two families of one degree are two independent families), W = (V_{ℓ₁} ⊕ … ⊕ V_{ℓ_n}) ⊗ V_j:
   - **both sectors hold invariant pair waves exactly when two families a ≠ b have |ℓ_a − ℓ_b| ≤ 2j;**
   - otherwise (in particular for one family, n = 1) every invariant pair wave has the sign (−1)^{2j}, the isolated pair's sign of C3 (b), (c);
   - the numbers are those of TC-2 with m_J = #{a : |ℓ_a − j| ≤ J ≤ ℓ_a + j, J − j ∈ ℤ}.
4. **The statement on file is corrected, not weakened** (section 7). "With a second orbital family about a third centre, rotation-invariant pair waves occur with both full-exchange signs, for every j" is false when it is read for every second family (j = ½ with an s and a d family: N₊ = 0, N₋ = 3; j = 0 with two families of different degree: N₋ = 0); read for some second family it is true, and weaker than TC-3 [Fix R554-4]. Its true form is item 3. The conclusion the boundary was written for stands at full strength: for every j there are third-centre classes (two families of equal degree; for j ≥ ½, also two families whose degrees differ by at most 2j) in which both signs occur, so C3's hypotheses (one relative vector, equal spectators, centre motion removed) are needed for the sign to follow from rotation.

---

## 1. What the gate says is owed

`reviews\PRE-PROOF-GATE-W2.json`, row R554, check 6: "HOLD: the card's statement is not drafted (register MISSING: 'the card's statement and proof (not drafted)'); the class 'a second orbital family about a third centre' has no definition on file". Waits: "the statement (derivation T1): the class of a second orbital family about a third centre". Check 7: "POSSIBLE: no Mathlib gap is named; to be re-assessed once stated". This derivation gives the class (section 2), the statement (sections 0, 4 to 6), its proof (TC-1, scratch Lean) and the card.

## 2. The setup in the words on file, before any calculation

- SPEC 3.3, (G): "For every j, every A : S² → V_j⊗V_j with A(R r̂) = (D_j(R)⊗D_j(R))A(r̂) for every rotation (one relative vector, equal spectators, centre motion removed): (TA)(r̂) = P_sA(−r̂) = (−1)^{2j}A(r̂) = R₁(2π)A(r̂); the invariant families number 2j+1, all in sign (−1)^{2j}; the opposite sector holds none; at zero separation the same. Boundary (general): with an exchange-odd spectator label, or a second orbital family about a third centre, invariants occur in both sectors."
- SPEC 3.3, (I): "TOY: one s and one p family about a third centre, 4 negative and 1 positive scalars".
- The register, R554: "With a second orbital family about a third centre, rotation-invariant pair waves occur with both full-exchange signs (the boundary of the isolated-pair hypothesis), for every j."
- The page, 2.3: "With a third centre or a spectator label that the exchange flips, both signs occur: the hypotheses matter."
- The page's toy T2 (7.4): "A third centre with one s and one p orbital family: the one-pattern space (V0 ⊕ V1) ⊗ V½ has dimension 8. Its pair waves unchanged by every common rotation … are 5: 4 of negative and 1 of positive full exchange."

**The class, as this derivation defines it (the gate's missing definition).** A *third centre* is a point about which each of the two patterns' place waves is written; it is held fixed, so a turn about it acts on each pattern's place and spin together and nothing reduces the pair to one relative vector. An *orbital family about the third centre* of degree ℓ ∈ ℕ is a (2ℓ + 1)-dimensional space of place waves about the centre that turns as V_ℓ (its radial part fixed). A *second orbital family* is a further, independent such family (of any degree, the same degree included: a second radial wave). The one-pattern space of the class is W = (V_{ℓ₁} ⊕ … ⊕ V_{ℓ_n}) ⊗ V_j, a pattern of spin j; the pair waves are W ⊗ W; a turn g acts by D_W(g) ⊗ D_W(g); the full exchange T swaps the two slots of W ⊗ W (place and spin together). The toy T2 is the member n = 2, (ℓ₁, ℓ₂) = (0, 1), j = ½.

This is the setup of SPEC 3.3 with one change only, the one the boundary names: the pair's place is written about a third centre instead of as one relative vector. Nothing else of the setup is changed.

## 3. Premises, laws, conservation

**Premise table.**

| Id | Statement | Label | Used in |
|---|---|---|---|
| TC-H1 | the one-pattern space carries place about the third centre and spin: W = O ⊗ V_j, O = ⊕_a V_{ℓ_a} | DEFINITION of the class (SPEC 3.1's H: "every internal space with its own Geometry, plus place"); the place waves are waves on M3, not an internal space | TC-3 |
| TC-H2 | the wave of the pair lives on W ⊗ W; the full exchange is the swap T | EX-P05 (UNTRACED, as SPEC 3.1 labels it) | TC-1 to TC-3 |
| TC-H3 | a turn acts on the pair by D_W(g) ⊗ D_W(g), on place and spin together | the spin Form S0 with M1 (GEO-S-5, S-g, S-i; UNTRACED, selected), as in C3 | TC-1 to TC-3 |
| TC-H4 | each orbital family about the centre turns as V_ℓ with ℓ ∈ ℕ | mathematics, once TC-H1 is granted (waves on a sphere of directions decompose into integer degrees) | TC-3 |
| TC-H5 | the families are independent copies (two of one degree are two different radial waves) | DEFINITION of the class | TC-3 |
| TC-H6 | the swap sign of the invariant of V_J ⊗ V_J is (−1)^{2J} | DERIVED: C3 (d), `AttrExclusion.invariant_pair_sign` (PROVED IN SCRATCH, representation data as hypotheses, met by SU(2), recomputed for 2J = 0 to 6 by CHECK-DRAFT-ATTR-EXCLUSION) | TC-2, TC-3 |
| TC-M | complete reducibility of the finite-dimensional representations of SU(2); the irreducibles V_J; the decomposition V_ℓ ⊗ V_j = ⊕_{J = \|ℓ − j\|}^{ℓ + j} V_J; Schur: (V_J ⊗ V_{J′})^{SU(2)} is zero for J ≠ J′ and one-dimensional for J = J′ | mathematics (theorems); not in Mathlib (the gap R551 and R572 name) | TC-2, TC-3 |
| SIGN-OBS | the sign of the change of the one-in-each-port reading, kind by kind | OBSERVED (photons S1, S2; helium-4 S3; rubidium-87 S4); electrons through S5's own reduction (IMPORT) | section 8 only |
| EX-P06, EX-P07 | one sign per kind; an admissible direction-free pair for every kind | UNTRACED | not used; named in section 8 |
| EX-P11, MIX | the two-port mixer and quadratic detector; the mixture reading | UNTRACED | section 8 only |

**Law list.** EX-P05, the joint wave on W ⊗ W (UNTRACED; on the law list as SPEC 3.1 has it; TC-1 to TC-3 are conditional on it, by name). M1, the joint turn of place and spin (UNTRACED; the same). The symmetrization of identical particles (IMPORT; not used). The relativistic connection of spin and exchange (IMPORT; comparison only, section 10). No law is introduced here. **Unreviewed laws and imports the results rest on:** EX-P05 and M1, by name; no IMPORT.

**Conservation.** None of A3.1 to A3.4 is used. "Unchanged by every turn" is the definition of the class of pair waves read (the direction-free class of SPEC 3.3, carried to a third centre), not a use of A3.4. No clock rate, no amount of energy and no causal boundary enters.

## 4. TC-1, the general statement, and its proof

**Statement.** As in section 0, item 1, for every group G, every two representations E, W over ℂ, every two maps ι_a, ι_b, π_a, π_b as given, every nonzero invariant u ∈ E ⊗ E with T u = ε u, and s ∈ {+1, −1}.

**Proof.**
1. *Invariance.* For every g: (ρ_W(g) ⊗ ρ_W(g))(ι_a ⊗ ι_b) = (ρ_W(g) ι_a) ⊗ (ρ_W(g) ι_b) = (ι_a ρ_E(g)) ⊗ (ι_b ρ_E(g)) = (ι_a ⊗ ι_b)(ρ_E(g) ⊗ ρ_E(g)). Applied to u, which every g leaves unchanged, it gives (ι_a ⊗ ι_b)u. The same for (ι_b ⊗ ι_a)u. So w_s is unchanged by every g.
2. *Swap.* T (ι_a ⊗ ι_b) = (ι_b ⊗ ι_a) T on E ⊗ E, so T(ι_a ⊗ ι_b)u = (ι_b ⊗ ι_a)(Tu) = ε (ι_b ⊗ ι_a)u, and T(ι_b ⊗ ι_a)u = ε (ι_a ⊗ ι_b)u. Hence T w_s = ε (ι_b ⊗ ι_a)u + s ε (ι_a ⊗ ι_b)u = s ε [(ι_a ⊗ ι_b)u + s (ι_b ⊗ ι_a)u] = s ε w_s, using s² = 1.
3. *Not zero.* (π_a ⊗ π_b)(ι_a ⊗ ι_b)u = (π_a ι_a ⊗ π_b ι_b)u = u and (π_a ⊗ π_b)(ι_b ⊗ ι_a)u = (π_a ι_b ⊗ π_b ι_a)u = (0 ⊗ π_b ι_a)u = 0. So (π_a ⊗ π_b) w_s = u ≠ 0, and w_s ≠ 0. ∎

**Lean.** `HoldDeriveA.exc_third_centre` (scratch, `ExcThirdCentre.lean`, sha256 `6b2f7312f7c5a54b452b1499a19da2bf790a256896d872f644576dca94d9f1a7`; compiled 20:51:55 PST, exit 0, no `sorry`; `#print axioms`: `propext`, `Classical.choice`, `Quot.sound`). The proof follows the three steps with `TensorProduct.map_map`, `TensorProduct.map_comm`, `TensorProduct.map_zero_left`, `TensorProduct.map_id`. The fourth projection identity of the first draft, π_b ι_a = 0, is not used and is not a hypothesis of the statement.

**The two boundary classes of 3.3 are both instances of TC-1.** For the third centre: E = V_J for a J that two families share, ι_a, ι_b its embeddings into the two families' parts of W, u the invariant of V_J ⊗ V_J (TC-H6: ε = (−1)^{2J}). For the exchange-odd spectator label of C3 (f): E the pair coefficients with a copy label, ι_a, ι_b the two label slots. Whether C3 (f), as it is drafted on direction-free waves over the group, is literally a substitution into TC-1 is not claimed here; the construction is the same (one invariant placed in two ordered copies, then ±). Listed for the controller (G2).

## 5. TC-2: how many invariant pair waves each sector holds, for every W

Let W = ⊕_J M_J ⊗ V_J, with M_J a space of dimension m_J (the multiplicity space; the turns act on V_J only) (TC-M).

1. W ⊗ W = ⊕_{J, J′} (M_J ⊗ M_{J′}) ⊗ (V_J ⊗ V_{J′}). The invariant vectors are ⊕_J (M_J ⊗ M_J) ⊗ (V_J ⊗ V_J)^{SU(2)} (Schur, TC-M), and (V_J ⊗ V_J)^{SU(2)} is spanned by one vector c_J. So there are Σ_J m_J² of them.
2. T acts on (M_J ⊗ M_J) ⊗ ℂc_J as (the swap of M_J ⊗ M_J) ⊗ (−1)^{2J} (TC-H6).
3. The swap of M_J ⊗ M_J has the eigenvalue +1 on a space of dimension m_J(m_J + 1)/2 and −1 on one of dimension m_J(m_J − 1)/2. Multiplying by (−1)^{2J} gives N₊ and N₋ of section 0, item 2. ∎

**When both sectors are occupied.** N₊ > 0 exactly when some integer J occurs or some half-integer J occurs at least twice; N₋ > 0 exactly when some half-integer J occurs or some integer J occurs at least twice. So both are positive exactly when some J occurs at least twice, or W holds an integer J and a half-integer J.

## 6. TC-3: the third-centre class

1. In W = (⊕_a V_{ℓ_a}) ⊗ V_j every ℓ_a is an integer (TC-H4), so every J of V_{ℓ_a} ⊗ V_j = ⊕_{J = |ℓ_a − j|}^{ℓ_a + j} V_J has J − j ∈ ℤ: (−1)^{2J} = (−1)^{2j} for every J in W. W holds no integer J together with a half-integer J.
2. One family's part V_{ℓ_a} ⊗ V_j holds each J at most once. So m_J ≥ 2 exactly when J lies in the ladders of two different families.
3. The ladders of families a and b (both stepping by 1 from endpoints congruent to j) share a J exactly when the intervals [|ℓ_a − j|, ℓ_a + j] and [|ℓ_b − j|, ℓ_b + j] meet. With ℓ_a ≤ ℓ_b the intervals meet exactly when |ℓ_b − j| ≤ ℓ_a + j and |ℓ_a − j| ≤ ℓ_b + j. The second always holds. The first is ℓ_b − j ≤ ℓ_a + j together with j − ℓ_b ≤ ℓ_a + j, and the latter always holds; so it is ℓ_b − ℓ_a ≤ 2j. [Fix R554-2]
4. By TC-2 with item 1: the sector of sign (−1)^{2j} holds Σ_J m_J(m_J + 1)/2 ≥ 1 invariant pair waves, and the opposite sector holds Σ_J m_J(m_J − 1)/2, which is positive exactly when some m_J ≥ 2, that is (item 3) exactly when two families have |ℓ_a − ℓ_b| ≤ 2j. ∎
5. For one family (n = 1) the invariant pair waves number 2 min(ℓ, j) + 1, all of sign (−1)^{2j}: a third centre alone does not open the opposite sector; a second family within 2j does.
6. The construction in the opposite sector is TC-1 with E = V_J for a shared J: w_{−1} = (ι_a ⊗ ι_b)c_J − (ι_b ⊗ ι_a)c_J has sign −(−1)^{2j}.

**The check** (`scripts_third_centre\third_centre_checks.py`, output beside it; exact integer arithmetic, no square root: each V_J in a basis with J₊ f_m = f_{m+1}, J₋ f_m = (J + m)(J − m + 1) f_{m−1}, so [J₊, J₋] = 2J_z is checked first; a vector is invariant exactly when its J_z value is 0 and J₊ sends it to 0). Not load bearing.
- The toy T2 (j = ½, ℓ = (0, 1)): N₊ = 1, N₋ = 4, as the page prints.
- A grid of 260 cases (2j = 0 to 5; one to three families of degrees 0 to 4, with repeats; three families only for 2j ≤ 3): the exact dimensions equal TC-2's formula in every case, and both sectors are occupied exactly when two families have |ℓ_a − ℓ_b| ≤ 2j, in every case; when one sector only is occupied, it is the sign (−1)^{2j}, in every case.
- Lines of the grid: 2j = 0, ℓ = (0, 1): N₊ = 2, N₋ = 0. 2j = 0, ℓ = (1, 1): 3, 1. 2j = 1, ℓ = (0, 2): 0, 3. 2j = 1, ℓ = (2, 2): 2, 6. 2j = 2, ℓ = (0, 2): 5, 1. 2j = 2, ℓ = (0, 3): 4, 0. 2j = 3, ℓ = (0, 3): 1, 6. 2j = 3, ℓ = (0, 4): 0, 5. 2j = 1, ℓ = (1): 0, 2.
- TC-1's construction done explicitly on six instances (2j, ℓ_a, ℓ_b, 2J) = (1, 0, 1, 1), (0, 2, 2, 4), (2, 0, 1, 2), (2, 1, 3, 4), (3, 0, 3, 3), (1, 2, 3, 5): the embeddings commute with J₊, J₋, J_z; c_J has swap sign (−1)^{2J}; w₊ and w₋ are nonzero, invariant, with swap signs (−1)^{2J} and −(−1)^{2J}.

## 7. What changes in the statement on file (a correction, not a weakening)

| Place | On file | True form (this derivation) |
|---|---|---|
| register R554; `OPEN_PROOFS.json` EXC15 | "With a second orbital family about a third centre, rotation-invariant pair waves occur with both full-exchange signs …, for every j." | "With orbital families about a third centre of which two have degrees that differ by at most 2j (equal degrees included), rotation-invariant pair waves occur with both full-exchange signs, for every j; if every two families differ by more than 2j, every invariant pair wave has the sign (−1)^{2j}." [Fix R554-1] Carried in Lean by TC-1 (both signs, every group); the "if" direction of the condition by TC-3 (mathematics) |
| SPEC 3.3, "Boundary (general)" | "… or a second orbital family about a third centre, invariants occur in both sectors" | the same with "two of whose degrees differ by at most 2j" [Fix R554-1] |
| the page, 2.3 | "With a third centre or a spectator label that the exchange flips, both signs occur" | "With a third centre and two orbital families whose degrees differ by at most 2j, or with a spectator label that the exchange flips, both signs occur; a third centre with one family, or with families further apart, keeps the sign (−1)^{2j}" |

Why this is a correction and not a weakening (PHYSICS_RULES.md item 9). The universal reading is false: the grid holds the counterexamples, and section 6 proves them for whole classes (every j and every family list with all |ℓ_a − ℓ_b| > 2j); read for some second family it is true, and weaker than TC-3 [Fix R554-4]. A false statement carries nothing; the true statement shows everything the false one was used for: C3's boundary needs only that some third-centre class opens both sectors, for every j, and TC-3 gives it (two families of equal degree, for every j). The pages are changed only by their builder, on the controller's word; nothing is edited here.

## 8. The anchor on the exchange sign, and the two approved general forms

**The anchor** (`sources\SOURCE-EXCHANGE-SIGN.md`, checked and fixed). What is OBSERVED is the sign of the change of the one-in-each-port reading at overlap, kind by kind: a fall for photons (S1, S2), helium-4 atoms (S3) and rubidium-87 atoms (S4); for electrons the fall of the excess noise (S5), from which the rise of the one-in-each reading is DERIVED through the experiment's own reduction (IMPORT). The sign η per kind is DERIVED on EX-P11 and the mixture reading (both UNTRACED); "a pure sector (w = 0 or w = 1) is bounded, not observed" (its [Fix 17]).

**What TC-3 says about the anchor's place in the chain.** For an isolated direction-free pair, rotation fixes the sector (C3: sign (−1)^{2j}). For a pair about a third centre with two families within 2j, rotation does not: both sectors hold invariant pair waves (TC-1, TC-3). So for such pairs rotation does not fix the sector. What fixes it is not yet understood (section 9): the candidate on file is the kind's exchange sign, EX-P06 (UNTRACED); the anchor reads, kind by kind, the sign of the change of the one-in-each-port reading for free pairs at a two-port mixer (OBSERVED), which under the mixture reading (UNTRACED) bounds the sector share on one side of ½ and does not read a pure sector ([Fix 17]) nor a pair bound about a centre. [Fix R554-5; narrowing N1] TC-1 to TC-3 use neither: they are mathematics on the class.

**`two_port_share_lossless` (R549, approved general form).** For every lossless two-port mixer U with share T and every a, b: read(η) = (T² + (1 − T)²)‖a‖²‖b‖² − 2ηT(1 − T)|⟨a, b⟩|², and a mixture with negative-sector share w reads w·read(−1) + (1 − w)·read(+1). This is the reading by which the anchor reads η for free pairs on a mixer. It is not a reading of a pair about a third centre: a pair bound about a centre is not two inputs of a mixer. No reading on file reads the sector share of pairs bound about a centre (section 9).

**`antisymmetric_norm_gram` (R545, approved general form).** For every N and every N one-slot states x₁, …, x_N: ‖Π₋(x₁ ⊗ … ⊗ x_N)‖² = det[⟨x_i, x_k⟩]/N!. Its instance N = 2 with ⟨x, y⟩ = 0 gives ‖Π₋(x ⊗ y)‖² = ‖x‖²‖y‖²/2: a product of two states from independent families with zero overlap lies half in each sector. TC-1's two waves are the sector parts of the ordered placement (ι_a ⊗ ι_b)c_J: (ι_a ⊗ ι_b)c_J = (w₊ + w₋)/2, the two halves of equal norm when ι_a, ι_b keep norms and their images have zero overlap (then ⟨(ι_a ⊗ ι_b)c_J, (ι_b ⊗ ι_a)c_J⟩ = 0, term by term the zero-overlap instance above). This is a consequence on the class; no claim rests on it, and no card is proposed for it (G7).

## 9. Where the derivation stops (not yet understood)

- **Which sector a pair of one kind bound about a centre occupies, when both are open.** TC-3 shows rotation leaves both open; the kind's sign (EX-P06, UNTRACED) would select one; why all pairs of a kind share one sign is the open item of SPEC 2.9 (the Granularity of the joint pattern). Not yet understood; nothing is offered to close it.
- **The wave of the pair itself (EX-P05)** and the joint turn of place and spin (M1) stay UNTRACED, as on file.
- **The "only if" half of TC-3 in Lean.** It rests on TC-M (complete reducibility, the decomposition of V_ℓ ⊗ V_j, Schur for SU(2)), which Mathlib does not hold (the gap R551 and R572 name). It is mathematics and it is derived here; its Lean is BLOCKED by that gap, and no claim needs it once the pages state the sufficient condition (section 7).

Searched before writing these items: `catalog_search.py` "invariant pair waves about a third centre occur in both exchange sectors" (nearest SPEC:attr-exclusion:3.3; a census README on part sectors, not this), "two orbital families about a fixed centre share a total angular momentum and give both exchange signs" (nearest OBJ:GRANULARITY:hef0599b3, MSG:1096, OBJ:GEOMETRY:D-26; none carries it), "multiplicity of a spin in the one-pattern space and the sign of the rotation invariant in the tensor square" (nearest SPEC 3.3, OBJ:GEOMETRY:S-i, MSG:662); `--lean-uses TensorProduct.comm TensorProduct.map`: 0 declarations. The SPEC's own archive search for this document (list (b)) is cited, not redone: nothing in the author's words after 27 November on exclusion.

## 10. Exactly where this goes against established physics

- **The premise of established physics, as a premise.** The symmetrization of identical particles: the pair space of a kind is the symmetric or the antisymmetric part of W ⊗ W, one per kind (IMPORT; not used). With it, the question of TC-3 does not arise: the kind's part is chosen first.
- **What the mathematics shows.** Without that premise, rotation about a third centre fixes the sector exactly when no total J occurs twice in one pattern's space, and then to the isolated pair's sign (−1)^{2j}; when a J occurs twice (two families within 2j), rotation leaves both sectors open. Bridge: wherever the symmetrization premise and C3 both apply, both give (−1)^{2j}; agreement is no result.
- **The observation that could decide** whether a kind's pairs bound about a centre occupy one sector only, where rotation leaves both open: the list of levels of two equal patterns bound about a centre in configurations where two families share a J (for two electrons about a nucleus, an s family and a second s or p family). The levels are OBSERVED; their assignment to configurations is IMPORT; not read here. Listed for the author as a worked example held (gate point 5): it is not computed and carries nothing.
- **General relativity (PHYSICS_RULES.md item 8).** No premise of general relativity is touched: no clock rate, no amount of energy carried between observers, no causal boundary. The step by which general relativity merges the frames' values into one boundary is not tested here.

## 11. The Lean obligation and the gate lines

The card: `TR\proof_cards\R554_exc_third_centre.md` (updated in place). Statement TC-1, as in section 4; PROVED IN SCRATCH. Chance: **LIKELY** (it is proved; placement needs the writer's build and one review). Mathlib: `TensorProduct.map`, `map_map`, `map_comm`, `map_zero_left`, `map_id`, `Representation`; no gap.

| Gate | TC-1 `exc_third_centre` |
|---|---|
| G1 claim | attr-exclusion C3, its boundary (SPEC 3.3 "Boundary (general)"; register R554) |
| G2 not already proved | none on file: catalog searches (section 9); `--lean-uses TensorProduct.comm TensorProduct.map`: 0; C3 (f) is a related construction on direction-free waves (section 4) |
| G3 general | every group, every E, W, every independent pair of copies, every invariant u, every ε; the two copies and s = ±1 are the one transposition the sign is read on, a number required for the transitive argument (R544 `kind_character` carries it to S_N) |
| G4 no special place | no region; the third centre is a point of the class's definition, not a place singled out by a hypothesis of TC-1 (TC-1 has no place at all) |
| G5 not one objection | the general statement of both boundary classes of 3.3 |
| G6 not weaker | it shows the register's statement on the class where it is true, for every group; section 7 |
| G7 needed | C3's boundary is unproved without it |
| G8 reported | new proofs N = 1 (TC-1, general), S = 0; worked examples W = 0 (one held: section 10); toy calculations T = 0 added (the page's T2 is unchanged) |
| G9 physics proof | one, beside TC-1, when it is placed (T6) |
| G10 reviewed | the checker's brief carries G1 to G9 |

## For the author

1. The words "with a second orbital family about a third centre, both signs occur" on the register, the SPEC and the page's 2.3 are true only when the two families' degrees differ by at most 2j (section 7). Corrected to the true statement; nothing weakened. Listed for you; the pages change only on the controller's word.
2. Worked example held (gate point 5): the levels of two electrons about a nucleus as the observation that decides which sector such pairs occupy where rotation leaves both open. Not computed; it waits for your yes by name.

## 12. Corrections applied

FIX-HOLD-A, Sunday 6 December 2026, from 21:55 PST (by `date`). Source: `TR\reviews\CHECK-HOLD-A.md`, its corrections R554-1 to R554-5 (its section 6), its narrowing N1 (its section 7) and its re-gate (its section 9). The check finds no statement that does not agree: TC-1 and TC-2 AGREE; TC-3, "the register's wording is false as written" and section 8 AGREE AFTER CORRECTION. Each change stands where the check places it, in the check's words, marked [Fix R554-n]. Copies before the fix, beside each file: `DERIVE-EXC-THIRD-CENTRE.before_fix.md` (sha256 `2e5dcf59…8893`), `TR\proof_cards\R554_exc_third_centre.before_fix.md` (`964cfb21…65d1`); the hashes after the fix are in `TR\reviews\FIX-HOLD-A_HANDBACK.md`.

- **[Fix R554-1]** §7, row 1 (register R554; `OPEN_PROOFS.json` EXC15), the true form: "With a second orbital family about a third centre whose degree differs from the first by at most 2j (equal degrees included)" replaced by the check's "With orbital families about a third centre of which two have degrees that differ by at most 2j (equal degrees included)"; the rest of the cell kept. §7, row 2 (SPEC 3.3): "whose degree differs from the first family's by at most 2j" replaced by "two of whose degrees differ by at most 2j", as the check says ("whose degree differs from the first family's" → "two of whose degrees differ"). The check's reason: TC-3's condition is on some two families; with three or more, "the first" is not defined.
- **[Fix R554-2]** §6, step 3: the sentence replaced by the check's three sentences (the condition |ℓ_a − j| ≤ ℓ_b + j, left out before, now stated; completeness; the result unchanged).
- **R554-3: not applied here, by the brief.** Its places are a page part and the Lean draft's docstrings; listed below for the page pass and the Lean fix round.
- **[Fix R554-4]** §0, item 4: the check's clause added after "is false when it is read for every second family", placed after the parenthesis of counterexamples that belongs to those words, so that the counterexamples stay with the reading they refute. §7, "Why this is a correction": the words "is false when it is read for every second family" do not stand there; the same content stands as "The universal reading is false: the grid holds the counterexamples …"; the check's clause is added at the end of that sentence.
- **[Fix R554-5] (narrowing N1)** §8, "What TC-3 says about the anchor's place in the chain": the old sentence replaced by the check's new words; the sentence after it ("TC-1 to TC-3 use neither: they are mathematics on the class.") kept.
- **The card** (`TR\proof_cards\R554_exc_third_centre.md`): no correction of the check is placed in it and its statement does not change; its gate line marked "re-gate: GO (CHECK-HOLD-A)", with the check's sentence "The claim wording to use is TC-3 with R554-1"; a line "Changes (FIX-HOLD-A)" added.

**Physics item 9, in so many words.** One narrowing, the check's N1 (R554-5), in the check's words. What: the sentence that the sector of a pair bound about a centre "comes from the kind's exchange sign … and the anchor's OBSERVED sign of the change". Where: §8. Why: the anchor, checked and fixed, carries only the sign of the change of the one-in-each-port reading for free pairs at a two-port mixer; under the mixture reading it bounds the share on one side of ½, it does not read a pure sector ([Fix 17]) and it reads no bound pair; the derivation's own section 9 calls the selection not yet understood. The premise of general relativity the weaker wording assumes: none (no premise of general relativity is touched). TC-1 to TC-3 keep their full strength. R554-1, R554-2 and R554-4 are completeness and wording; nothing else is narrowed, and no narrowing is added here.

**Left as written** (a sentence that states a corrected result at a place the check does not name; listed, not changed):
- R554-1: the card's "Claim carried" line, which quotes §7 as first written ("a second orbital family whose degree differs from the first by at most 2j").
- R554-4: "For the author", item 1 ("are true only when the two families' degrees differ by at most 2j"): on the reading "for some second family" the words on file are true for every j (the check, 1.5).
- R554-5: the card's Anchor line ("The exchange sign per kind, OBSERVED as the sign of the change, … is what selects a sector where TC-1 leaves both open"). §9, first item ("the kind's sign (EX-P06, UNTRACED) would select one") states the same candidate as the new §8 and is not listed.
- Out of date, not named: the state line as first written ("not yet checked (T2 owed)") is kept below the new state line as the record; §6 "The check" describes the scripts as first run (this section gives the run after the fix).

**For the page pass and the Lean fix round** (R554-3, named by the check; NOT edited here):
- `TR\docs\attr-exclusion\parts\p07_s5.html` line 31: "with a second orbital family about a third centre, invariant pair waves occur in both sectors".
- `TR\docs\attr-exclusion\codex_draft\AttrExclusion.lean`, the docstrings at lines 374 to 375 and 977 to 978: "a second orbital family about a third centre, with invariants in both sectors".
- New in each, the check's words: "two orbital families about a third centre whose degrees differ by at most 2j, with invariants in both sectors". The check's reason: the universal reading is false (its 1.5).
- Found by a search of `TR\docs\attr-exclusion\` (places the check does not name; listed, not changed): the same row in the assembled page `attr-exclusion.html` line 759 and its renders `renders\dark_s5.html`, `renders\light_s5.html` line 236; the reply's copy of the two docstrings, `codex_draft\CODEX_REPLY.md` lines 458 and 1061; `OPEN_PROOFS.json` line 75 (EXC15) and `SPEC.md` line 38 ("Boundary (general)"), whose true forms §7 gives; the page's 2.3, `parts\p04_s2.html` line 7 ("With a third centre or a spectator label that the exchange flips, both signs occur", §7 row 3; the check, 1.5: false for one family); `parts\p05_s3.html` line 59 ("both sectors occur ((f); a third centre: T2)") and the toy T2's last sentence, `parts\p09_s7.html` line 36 ("With a third centre both sectors hold invariant pair waves"), each false if read for every third centre (one family keeps the sign (−1)^{2j}, TC-3); `parts\p05_s3.html` line 57 and `parts\p09_s7.html` line 152 (with their copies in `attr-exclusion.html` lines 507 and 949 and the renders) name the class as "a second orbital family about a third centre" and claim no sign.

**Candidates for the next check** (a change that seems to follow from a correction; none applied):
1. From R554-1: the card's "Claim carried" line.
2. From R554-5: the card's Anchor line, which says the exchange sign per kind selects a sector.
3. From R554-4: "For the author", item 1.

**Not corrections, not carried in:** the check's 1.3 (a second route to the "exactly"), its Lean instance `exc_equal_degree` (scratch, written to test the statement, not proposed as a card: the check, section 9), its 1.10 objections, its section 10 (what is not yet understood, unchanged from §9 here).

**The scripts, re-run** (each a byte-identical copy run in `TR\reviews\FIX-HOLD-A_work\`, so that no file on record is rewritten; outputs and `runs.txt` there). `python -I -B -X utf8 third_centre_checks.py` (21:59:13 to 21:59:19 PST): exit 0, every line as derived (True where it states the result; the toy T2 1 and 4; the 260 cases), output byte-identical to the stored `scripts_third_centre\third_centre_checks_output.txt` (sha256 `109e94f0…2ce3`). The check's `r554_third_centre_check.py` (22:00:17 to 22:00:38 PST): exit 0, the 260 cases and the 3952 cases with 0 disagreements; its output equal to the check's `r554_third_centre_check_output.txt` in every line but the last, the run time ("time (s): 21.1" there, "20.5" here).

**Lean compiled again** (21:57:44 to 21:57:53 PST, by `date`): `LEAN\patterns_codex2\fix_hold_a\FixR554.lean`, the checker's `CheckExcThirdCentre.lean` with only the namespace and one header line changed, `lake env lean` from `LEAN\patterns`: exit 0, no `sorry`, no warning; `exc_third_centre` (the card's statement) and `exc_equal_degree` each on `propext`, `Classical.choice`, `Quot.sound` only (output `FixR554_compile_output.txt` beside it).

**`GR\project\tools\check_words.py` after the fixes:** see the state line.
