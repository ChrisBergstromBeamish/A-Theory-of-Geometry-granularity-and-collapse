# The standing-wave axiom: the mathematics under each sentence

Version 0.5, 18 December 2026. Codex checked version 0.4 (run `standing_wave_v04_check_math`; its reply is `codex_check_v0.4/REPLY_check_math.md`): 14 items; all 8 proved items true, none false, none with a step missing. Two corrections from its findings, neither to a proof: item N5b is split in three (N5b, N5c, N5d), because version 0.4 put a premise, a defining value and an observation under one label and wrote h where the unit is ħ = h/(2π); and the heading of section 0 now says which sets are finite. Before that: Version 0.4, 18 December 2026. One correction to version 0.3, in item N5b: what fixes the unit s. Versions 0.1 to 0.3 misstated the register's row AN-1 there; the inventory of what is left to fix found it (`fixing/TO_FIX_v0.1.md`, disagreement D-02). No mathematics changed. Before that: Version 0.3, 18 December 2026. Version 0.2 was checked by Codex (run `standing_wave_v02_check_math`; its reply is `codex_check_v0.2/REPLY_check_math.md`): 14 items; of the 8 proved items, 6 true as written, none false, 2 true with a step missing in the proof (N3b, N7b). The two steps are printed here, marked "(v0.3)". Before that: Version 0.2, 18 December 2026. Written by Claude (the lead). Version 0.1 was checked by Codex (gpt-6.3-astra, effort high; run `standing_wave_v01_check_math`; its reply is `codex_check_v0.1/REPLY_check_math.md`): 14 items; of the 8 proved items, 5 true as written, 2 false in an added clause (N7b, N8) and 1 true with its proof not printed (N4a); N9 true. This version takes in the findings the lead checked and agrees with, each marked "(v0.2)".

**What this file is.** Each numbered sentence S is prose, copied word for word. S1 to S6 are the axiom as the author confirmed it on 2 December 2026 (`AXIOM_STANDING_WAVES_v0.5.md`; msg_1047: "yes"). S7 and S8 are the author's words of 30 November 2026 (msg_865). Under each sentence stands its mathematics N. Only the mathematics carries anything. Where the mathematics says less, more, or something other than the sentence, a line "DIFFERENCE" says so.

**Labels.** DEFINITION: names an object, claims nothing. MATHEMATICS: a statement with its proof, true in every case of the setting. OBSERVED: what an instrument registered, with its source. MODEL PREMISE: a starting point of the model, not observed. NOT FIXED: something the model has and nothing on file fixes.

## 0. The setting (general; every index set is finite: the points, the waves and the turns)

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

**N5b (MODEL PREMISE, as the register's row AN-1 has it; v0.5).** s = ħ, with ħ = h/(2π). The register's words: "One unit, s = ħ, by the standing-wave axiom"; "Planck's action: OBSERVED, used as the anchor (msg_874)".

**N5c (DEFINITION of the unit's number, the SI's; v0.5).** h = 6.62607015 × 10⁻³⁴ J s exactly. The register's words for it: "SI's defining value of h (I2, IMPORT)". So s = ħ = h/(2π) = 662607015/(2π·10⁴²) J s exactly, which is 1.0545718176461563912624280033 × 10⁻³⁴ J s at the digits the register prints. This file does not use the number.

**N5d (OBSERVED, the test of the unit; v0.5).** Millikan 1916 (Phys. Rev. 7, 355: stopping potentials against the frequencies of spectral lines; the printed slopes are on file, read from page images of the scan) and Millikan 1913 (oil-drop timings and voltages). The register's words: they "do not fix it": "ħ fixes, by the axiom; Millikan's two routes test it".

(v0.4, v0.5) Versions 0.1 to 0.3 said under N5b that Millikan 1916 fixes s; that misstated the register's row. Version 0.4 wrote "the number of the unit, h"; the unit is ħ = h/(2π), and the SI's defining value is that of h.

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
