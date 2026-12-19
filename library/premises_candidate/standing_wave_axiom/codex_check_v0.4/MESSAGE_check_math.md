# THE LIMIT (read this first)

Your current folder is empty. Everything you need is in this message. Never read, list or search any path outside
your current folder: no absolute drive path, no "..", no home or user folder, and no environment variable that points
outside. Nothing outside is needed, and what is there is private. Run no command that reaches outside. Your whole
result is your final answer.

# NOTE ON THE ITEM NAMES OF THIS RUN

In this run the items of the document are named N1 to N9a, not M1 and so on. Where the task below names particular items of another document (M1, M2a, M2b, M3f, M5a, M6, M8, M9b, M9c, M10c, M10d, M11c, M12, M13, M14, M15a, M15b), disregard those names and apply the instruction to every item of THIS document. The document cites items of another file and names of Lean statements on file; they are not given here: say so where a step leans on one, and check everything else.

# TASK: check the mathematics under each sentence

You are given one document (below, between the marks). Each numbered sentence S in it is prose. Under it stands
mathematics M with a label. The prose carries nothing: only the mathematics does. Your job is a check. You write no
replacement text for any sentence and no new wording for any definition. You give findings.

For EVERY item M of the document (M1, M2a, M2b, ... to the last item of its last section), give one block with these
four answers:

1. WELL FORMED? Is every object it uses defined before it, with every case covered? YES, or the exact gap.
2. TRUE? (for items labelled MATHEMATICS) Is the statement true exactly as written, for every case of its setting,
   and is the printed proof valid step by step? Answer TRUE, FALSE, or TRUE BUT THE PROOF HAS A GAP. If FALSE: give
   a counterexample as a whole class of cases where you can, and also one smallest concrete instance, labelled as an
   instance. If the proof has a gap: name the step. Recompute every number the document prints (in M3f only the
   arithmetic 17 to the powers 4 and 5; M10c; M10d; M11c for one small N of your choice with two values of the turn
   factor; M14; M15a and its form in d dimensions) and print your own value beside the document's.
3. DOES IT SAY WHAT THE SENTENCE SAYS? Compare M with its sentence S. Answer AGREES, M SAYS LESS, M SAYS MORE, or
   M SAYS SOMETHING ELSE. State each difference in one line. Say whether each printed "DIFFERENCE" line is right,
   and list every difference it misses.
4. IS ANYTHING IN THE SENTENCE CARRIED BY NO MATHEMATICS? List the words or clauses.

Then three lists:

A. Hidden premises: anything an item labelled MATHEMATICS uses that is neither in its stated hypotheses nor in
   section 0 of the document.
B. Generality: any item that holds only in a special case while its wording reads as general; any use of an
   approximation (M14 states an exact inequality, and M10c holds one calculation labelled as a calculation: say
   whether each is what it claims to be).
C. Consistency: any two items that contradict each other, and any item that contradicts its own label.

The rules of this check:

- General case. A statement must hold for every finite set, every number of steps and every number of coordinates
  of its setting. A statement about one, two or three of something is a finding, unless the mathematics itself
  produces the number.
- No approximations. An inequality is exact; "about" is not.
- Full precision. Every number at every digit you can justify. Never round inside a calculation.
- Do not weaken a statement to make it true. If a statement is false, say so. If a stronger statement is true, say
  that too.
- Do not bring in physics that the document does not state. This task checks the mathematics, and the agreement of
  the mathematics with the prose, and nothing else. Do not compare with textbook physics in this task.
- Answer from this message alone.

End with one line: the number of items checked, and how many are TRUE, FALSE, and TRUE BUT THE PROOF HAS A GAP.

# WORDS (the author's trip wire; it holds for your whole answer)

Three words are never used in this work, in any sense, mathematical senses included: "field", "operator" and "flux",
with their plurals and compounds. Two phrases are never used: "gravitational coupling" and "charge coupling". The
words "law" and "laws" mark a place where something is not understood: never use them to close a step.

- In your own sentences use none of them. Name the thing itself: a function on a set, a linear map, a number system
  by its own name (the real numbers, the complex numbers), an integral over a surface.
- Where a source's own term holds one of them (a textbook's name for a theory or an equation, or a sentence that you
  quote from the document), write that term inside quotation marks and put [SOURCE TERM] directly after it. Do this
  only where the source cannot be named without it.
- As the last line of your answer, after the line of totals, give the number of [SOURCE TERM] marks you wrote.

# STANDING RULES OF THIS WORK THAT REACH A CHECK OF MATHEMATICS (rules 9 to 12, word for word)

9. **No watering down.** the author, 20 November 2026: "make the hard rules that 1. Codex is not allowed to water down any of the physics. 2. You are not allowed to to water down any of the physics without telling me." And: "It's going to be very easy for the AI to drift into assuming GR is right, and we need to stop it from doing this every step of the way."
   - Codex is not allowed to water down any of the physics. Every Codex brief carries this rule, and so does Codex's global instruction file.
   - Claude is not allowed to water down any of the physics without telling the author. If it does, the reply to the author says, in so many words, what was weakened, where, and why.
   - Watering down includes: writing a result as weaker than the math shows; calling a result "not derived", "not shown", "not tested" or "open" when the document derives it; adding a caveat, a softer word or a "but"; putting the burden on the document instead of on general relativity's premise; leaving a result out.
   - Before writing any of these, find the place in the document where the result is derived, and name the premise of general relativity that the weaker wording assumes.
   - Every AI reviewer gets the list of unfounded objections, with the place in the document that refutes each.

10. **We can never have a rule.** the author, 27 November 2026: "We can fix as long as there are parameters to fix. We can never have a rule. A rule means we don't understand something." And: "I never make rules. The observations above can be one of two things. 1. Constraints used to help us choose geomery, or 2. observations that can be used as anchors to fully numerically define the geometry."
   - Never offer a rule of physics to be imposed, adopted or added, and never write that a rule is the author's to make. Where a derivation stops, say what is not yet understood.
   - Every Codex brief and every AI reviewer gets this rule.

11. **Always full precision.** the author, 2 December 2026: "we need a rule to always use full precision during calculations and when updating the geometry. Before, AI agents only used 2 significant figures and our calculations were off be alot."
   - Carry every number at every digit its source gives, with its uncertainty and its unit. Exact values stay exact: whole numbers, fractions, π, and constants fixed by definition.
   - Calculate in exact arithmetic where it is possible. Otherwise use double precision at least, and arbitrary precision wherever error can build up. Never round a value in the middle of a calculation.
   - Round only to display a result, and say how many digits are shown. The stored value stays full.
   - When a constant of the Geometry, of Granularity or of the Collapse is fixed or updated, store its full value, its uncertainty, its unit and the anchor that fixes it. Never store a rounded value.
   - A number whose anchor cannot give about 10 significant digits needs an explicit decision on its uncertainty. Never cut digits off and never pad them.
   - A rounded number carried into a calculation is an error to report.
   - Every Codex brief and every AI reviewer gets this rule.
12. **Fewest proofs, general case.** the author, 3 Dec: "Every single proof needs to be in the general case." Before any proof: `PROOF_GATE.md`. Before any audit, proof-chain edit or document gate: the proof-chain process, `<Claude> Code Handoff docs\GR-Dec 3\project\PROOF_CHAIN_PROCESS.md` (the author, 8 Dec: one question per proof, general or use case; a use case is never narrowed; added on his "yes", msg_1638).

# THE DOCUMENT

===== BEGIN DOCUMENT =====
# The standing-wave axiom: the mathematics under each sentence

Version 0.4, 18 December 2026. One correction to version 0.3, in item N5b: what fixes the unit s. Versions 0.1 to 0.3 misstated the register's row AN-1 there; the inventory of what is left to fix found it (`fixing/TO_FIX_v0.1.md`, disagreement D-02). No mathematics changed. Before that: Version 0.3, 18 December 2026. Version 0.2 was checked by Codex (run `standing_wave_v02_check_math`; its reply is `codex_check_v0.2/REPLY_check_math.md`): 14 items; of the 8 proved items, 6 true as written, none false, 2 true with a step missing in the proof (N3b, N7b). The two steps are printed here, marked "(v0.3)". Before that: Version 0.2, 18 December 2026. Written by Claude (the lead). Version 0.1 was checked by Codex (gpt-6.3-astra, effort high; run `standing_wave_v01_check_math`; its reply is `codex_check_v0.1/REPLY_check_math.md`): 14 items; of the 8 proved items, 5 true as written, 2 false in an added clause (N7b, N8) and 1 true with its proof not printed (N4a); N9 true. This version takes in the findings the lead checked and agrees with, each marked "(v0.2)".

**What this file is.** Each numbered sentence S is prose, copied word for word. S1 to S6 are the axiom as the author confirmed it on 2 December 2026 (`AXIOM_STANDING_WAVES_v0.5.md`; msg_1047: "yes"). S7 and S8 are the author's words of 30 November 2026 (msg_865). Under each sentence stands its mathematics N. Only the mathematics carries anything. Where the mathematics says less, more, or something other than the sentence, a line "DIFFERENCE" says so.

**Labels.** DEFINITION: names an object, claims nothing. MATHEMATICS: a statement with its proof, true in every case of the setting. OBSERVED: what an instrument registered, with its source. MODEL PREMISE: a starting point of the model, not observed. NOT FIXED: something the model has and nothing on file fixes.

## 0. The setting (general; every set is finite)

- X, a finite nonempty set. A wave is a vector ψ ∈ ℂ^X.
- A **trip table** is a unitary X × X complex matrix C: C†C = 1. Cψ is the wave after one trip.
- s > 0, a real number: the unit. A, a real number: the action of a trip. J = A/(2π): the reading of the turn.
- For R ≥ 1 and a complex number μ: S_R(μ) = Σ_{r=0}^{R−1} μ^r.

## 1. The axiom

### S1. "Only standing waves exist."

**N1 (DEFINITION).** For a trip table C, a wave ψ ≠ 0 **exists for C** (is standing for C) when Cψ = ψ.

**DIFFERENCE.** The sentence speaks of every wave. The definition speaks of one trip table at a time. Which trip tables a wave must pass is N9.

### S2. "A wave that makes trips round a closed turn of its Geometry exists only if its trips add in step."

**N2 (MATHEMATICS).** For a trip table C and a wave ψ: (Σ_{r=0}^{R−1} C^r ψ = R·ψ for every R ≥ 1) if and only if Cψ = ψ.
Proof. If Cψ = ψ every term is ψ. Conversely R = 2 gives ψ + Cψ = 2ψ. ∎
So "its trips add in step" is: R trips add up to R times the wave.

### S3. "Otherwise it interferes with itself and cancels."

**N3a (MATHEMATICS).** If Cψ = μψ with ψ ≠ 0 and μ ≠ 1, then |μ| = 1 and Σ_{r=0}^{R−1} C^r ψ = S_R(μ)·ψ with S_R(μ) = (1 − μ^R)/(1 − μ). So its norm is at most 2‖ψ‖/|1 − μ| for every R, and it is exactly zero exactly when μ^R = 1.
Proof. C unitary gives |μ| = 1. The sum is the finite geometric sum, and |1 − μ^R| ≤ 2. ∎

**N3b (MATHEMATICS).** Let P be the orthogonal projection onto {χ : Cχ = χ}. For every ψ, (1/R)·Σ_{r=0}^{R−1} C^r ψ tends to Pψ as R grows.
Proof. C = Σ_μ μ·P_μ with orthogonal projections P_μ over its eigenvalues μ (all of size 1), P_1 = P. The average is Σ_μ (S_R(μ)/R)·P_μψ; the term μ = 1 is Pψ, and each other term has norm at most 2‖P_μψ‖/(R·|1 − μ|). (v0.3) If 1 is not an eigenvalue of C, then P = 0 and there is no term μ = 1. C has finitely many eigenvalues, so the other terms are finitely many and their sum tends to 0 as R grows. ∎

**DIFFERENCE.** "Cancels" is exact only for the R with μ^R = 1. For every R the sum of a part that is not in step stays bounded while the sum of a part in step grows as R; that is what N3b says.

### S4. "One trip multiplies the wave by e^(iA/s), with no loss."

**N4 (MODEL PREMISE).** A wave ψ that makes a trip of action A satisfies Cψ = e^(iA/s)·ψ.

**N4a (MATHEMATICS).** For real A and s > 0, |e^(iA/s)| = 1. A number μ with Cψ = μψ for some ψ ≠ 0 and a unitary C has |μ| = 1. (v0.2) Proof: for a real x, |e^(ix)| = 1; and ‖ψ‖ = ‖Cψ‖ = |μ|·‖ψ‖ with ‖ψ‖ ≠ 0. ∎ ("With no loss" is: the factor has size 1; equivalently the trip table is unitary on that wave.)

**DIFFERENCE.** The sentence states N4 as a fact. N1 alone does not give it: the Lean on file proves that "the wave exists exactly when its trips add in step" selects nothing unless the trip's factor is e^(iA/s) (`tripPhase_not_implied`). So N4 is a premise of its own inside the axiom. (v0.2) N4 speaks of one wave and its action A; it does not say that every wave of a trip table has the same A.

### S5. "A is the trip's action (A = 2πJ for a turn with reading J), and s is the unit fixed by Planck's action."

**N5a (DEFINITION).** J = A/(2π).

**N5b (OBSERVED, the test of the unit; v0.4, corrected).** What the register's row AN-1 says, in its words: "One unit, s = ħ, by the standing-wave axiom"; "Planck's action: OBSERVED, used as the anchor (msg_874); its number is SI's defining value of h (I2, IMPORT)"; Millikan 1916 (Phys. Rev. 7, 355: stopping potentials against the frequencies of spectral lines; the printed slopes are on file, read from page images of the scan) and Millikan 1913 (oil-drop timings and voltages) "do not fix it": "ħ fixes, by the axiom; Millikan's two routes test it". So the observed lines of this axiom test the unit. The number of the unit, h = 6.62607015 × 10⁻³⁴ J s exactly, is a defining value of the SI, which the register labels IMPORT. (v0.4) Versions 0.1 to 0.3 said here that Millikan 1916 fixes s. That misstated the register's row. This file does not use the number.

**DIFFERENCE.** "The trip's action" has no definition in this file: A is a given real number. For the electric turn the Lean on file proves that the action of one trip is 2πJ_Q (`electric_turn_action`).

### S6. "The wave exists ⟺ e^(2πiJ/s) = 1 ⟺ J = n·s, with n an integer."

**N6 (MATHEMATICS).** Let ψ ≠ 0 with Cψ = e^(2πiJ/s)·ψ (N4 with A = 2πJ). Then: ψ exists for C ⟺ e^(2πiJ/s) = 1 ⟺ there is an integer n with J = n·s.
Proof. Cψ − ψ = (e^(2πiJ/s) − 1)·ψ and ψ ≠ 0, so Cψ = ψ exactly when e^(2πiJ/s) = 1. For a real x, e^(2πix) = 1 exactly when x is an integer; take x = J/s. ∎
(In Lean on file: `wave_exists_iff_wholeTurn`, `wave_exists_iff_int`, `wholeTurn_iff`, in `CollapseFromObservation/TripsWholeTurn.lean`.)

## 2. Several turns

Setting: a finite nonempty set 𝒜 of turns. For each a ∈ 𝒜 a finite nonempty set X_a and a trip table C_a on it. The wave is on the product of the X_a. T_a is the table that makes one trip round turn a and leaves the other turns alone (C_a on the factor a, the identity on the others). The T_a commute with one another. A **product wave** is ψ = ⊗_a ψ_a with ψ_a ≠ 0 and C_a ψ_a = u_a·ψ_a; then |u_a| = 1 and T_a ψ = u_a·ψ. For a list of whole numbers p = (p_a), p_a ≥ 0, the **joint trip** T^p is the product of the T_a^(p_a): p_a trips round each turn a.

### S7. "we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future."

**N7a (DEFINITIONS, the two readings on file).** For a product wave: **each turn alone**: u_a = 1 for every a (in Lean on file: `DSpace u := ∀ a, u a = 1`). **All turns together**: Π_a u_a = 1 (in Lean on file: `DJoint whole := whole = 1`).

**N7b (MATHEMATICS).** Each turn alone implies all turns together. (v0.2) The converse does not follow: among lists of factors of size 1 it fails whenever 𝒜 has at least two turns a ≠ b (u_a = u_b = −1 and u_c = 1 for the others). For given trip tables it fails exactly when they have factors u_a, not all equal to 1, whose product is 1; given tables need not have such factors. (v0.3) Proof of the last sentence: a product wave with factors u_a meets "all turns together" and not "each turn alone" exactly when the product of the u_a is 1 and some u_a is not 1; and for every choice of one eigenvalue u_a of each C_a there is a product wave with those factors (take an eigenvector of each). ∎
Proof. A product of ones is one; (−1)·(−1) = 1. ∎

**DIFFERENCE.** The sentence says "in all internal dimensions". It does not say whether that is each turn alone or all turns together. "In the past and future" is a trip in t; a trip in t is written in the file of premise 2 (its items M16a, M16b) and is not taken up here.

### S8. "There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave) can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea."

**N8 (MATHEMATICS).** Let 𝒜 = {a, b} and ψ = ψ_a ⊗ ψ_b a product wave. For the joint trip T_a·T_b (one trip round each): ψ exists for T_a·T_b if and only if u_a·u_b = 1, that is u_b = conj(u_a). In particular with u_a ≠ 1: ψ_a does not exist for C_a (v0.2: by N3a the sum of its trips stays bounded, and is exactly zero only for the numbers of trips R with u_a^R = 1; by N3b its average tends to zero), and ψ exists for the joint trip exactly when u_b = conj(u_a).
Proof. T_a T_b ψ = u_a u_b ψ; and |u_a| = 1 gives 1/u_a = conj(u_a). ∎
In readings, with u_a = e^(2πiJ_a/s) and u_b = e^(2πiJ_b/s): u_a u_b = 1 exactly when J_a + J_b = n·s for an integer n, and u_a ≠ 1 exactly when J_a is not a whole multiple of s.

**N9 (MATHEMATICS, which trips are made decides).** Let Λ be a set of lists p (the joint trips that are closed paths of the Geometry). A product wave ψ exists for every T^p with p ∈ Λ if and only if Π_a u_a^(p_a) = 1 for every p ∈ Λ.
- If Λ holds, for each turn a, the list with p_a = 1 and the others 0 (a trip round one turn alone is a closed path), the condition is each turn alone: u_a = 1 for every a.
- If Λ holds only the list with every p_a = 1 and its repetitions, the condition is all turns together: Π_a u_a = 1.
Proof. T^p ψ = (Π_a u_a^(p_a))·ψ and ψ ≠ 0. ∎

**N9a (NOT FIXED).** The set Λ: which joint trips are closed paths of the Geometry.

**DIFFERENCE.** S8 allows a pattern in one space that exists only as part of a larger standing wave. That is N8 with u_a ≠ 1. By N9 it can happen only if a trip round that one turn alone is not among the trips the wave makes; if it is, the pattern does not exist for that trip (N1), and the sum of its trips behaves as N3a and N3b say (v0.2). The sentence does not say this. The author's words of 18 December 2026 ("it needs to be stable"; "My gut feeling is that the carrier wave can close over multiple trips", msg_2154) are N8 with the carrier as turn a; they need the same thing of Λ.
===== END DOCUMENT =====
