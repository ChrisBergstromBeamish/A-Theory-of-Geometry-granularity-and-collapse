# DERIVE-KEPT-READINGS: the readings a collapse keeps on each space, one per degree of freedom; what the past and the future add; what "anything happens" and "a choice" require; the flavour and lepton tags

**State line.** Written by DERIVE-KEPT-READINGS (template T1), Sun Dec 6 16:21 PST 2026 (by `date`). THEORY_COMMON read; GR_PROMPT.md read (sections 4 and 5: conservation enters here only as the list of totals of axiom A3, each named by its item). Done: Steps 1 to 5 below, general in every space and every degree of freedom; 33 exact checks pass (`scripts\kept_readings_checks.py`, output `scripts\kept_readings_checks.out.txt`; one of them, T1 and T2, a toy calculation in its box). No Lean written; no page, SPEC, register, LEDGER_*.md file, registry, FROZEN or Lean file changed. Next: the independent check (T2, CHECK-KEPT-READINGS) with the list of unfounded objections of Section 7; then the minimum-chain audit of the one card marked WRITE (Section 6).

Paths: TR = `TR\`; AX = `LEAN\patterns\reports\unified\axioms_premises\`.

---

## 0. The author's words, the question, and the three meanings of "keep"

### 0.1 His answer (msg_1455, 6 December 2026, word for word; archived at `GR-Dec 3\chris_words\msg_1455_2026-12-06_q3_readings_per_degree_of_freedom_collapse_lets_life_choose.txt`)

He quoted: "On each internal space, a collapse keeps one reading as the particle's attribute, but which one is not fixed on file for any space. On colour, for example, it could be the circuit's reading or another closed cycle's." And answered:

> "I don't think one reading is enough. If there are three degrees of freedom, I think we need three reading (I think). We also collape the past and the future so we can encode velocity. For this, I think we can also "ask what the physics requires" and use that as a constraint. The real hint here is that "collapse is required for life to exist". Our guiding principle can be that is is what allows life to make choices. I think the planks constant is useful here. This is what allows life to make choices (I think the ability to collapse things) is actually the most important ability of what makes life. So, we can think about what would be required for life to choose to do things, and also what is required for anything to happen. Our guiding principle here is that this part of the universe was designed very elegantly so that life can exist and have free will to make choices. We want to stay grounded in physics and math, but this is what the math seems to be telling us."

### 0.2 His earlier words that point the same way (HINT; each quoted from his archive)

- msg_871 (30 November 2026): "The collapse happens on either (a) every space, or (b) every dimension. So, if we have 26 dimensions, there would be 26 different collapses." And: "Finally, remember that it happens in all times as well. This is how motion is carried to the next frame (t+1). When we collapse at t, we also collapse at t+1, t-1, etc. […] Otherwise, there's no way to encode motion in the geometry." And [Fix C17: his sentence on velocity, from the archive; a HINT on Step 2]: "I think we might need to include this other premsise (how collapse encoded velicity vectors) via collasing at all points in time. This also shapens the idea that the wave function cannot interfere with the past and future versions of itself." (One sentence and the last of that paragraph are left out at […] and after "geometry."; the whole message is in the archive.)
- msg_865 (30 November 2026), as the standing-wave axiom's file quotes it: "The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future." [Fix C17: its second half, from the archive; a HINT on Step 1]: "There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave)  can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea."
- msg_1454 (6 December 2026), on SEPARATE: "It just is. We can say "It was to. Otherwise, life could not exist"."
- msg_895 (30 November 2026), pointer only: life "subtly change[s] the collapse, but always within the planks constant"; "The planks constant allows for uncertaintly which is also required for life to "Choose a future world"." msg_898: "Belief alters reality via collapse" is a hypothesis, NOT claimed. msg_899: the life work is lowest priority. **LIFE-1 stays on hold; it is not written here.**
- msg_919 (30 November 2026): "collapse can only choose between options that granularity provides".
- msg_1446 (6 December 2026): "We assume possibilities exist unless we can prove they can't."

### 0.3 His setup, in his words, and how each hint is used (his words are hints: they say where to look and carry nothing)

| His words | Where it sends the derivation | What carries the result |
|---|---|---|
| "If there are three degrees of freedom, I think we need three reading" | Step 1: find the number of readings that the Geometry and the standing-wave axiom give per degree of freedom | the standing-wave axiom (AXIOM), each space's Form (UNTRACED), mathematics |
| "We also collape the past and the future so we can encode velocity" | Step 2: what an outcome must hold for motion to be carried, on M3,1 and on each internal space | registry 2.3 (JUST IS), the wave law's order, mathematics, an observed fringe |
| "what is required for anything to happen" | Step 3: the named requirement REQ-HAPPEN (HINT) | mathematics; what follows with it and without it |
| "what would be required for life to choose to do things" | Step 3: the named requirement REQ-CHOICE (HINT) | mathematics; what follows with it and without it |
| "I think the planks constant is useful here" | Step 3: the unit s = ħ of the whole readings | anchor AN-1 (OBSERVED, used as the anchor) |

### 0.4 The question (Collapse list, question 3, `TR\library\COLLAPSE_LIST_FOR_THE_AUTHOR.md`; `LEDGER_COLLAPSE.md` rows C20 with C41 and C68)

Which reading a collapse keeps on each internal space as the attribute (NOT FIXED on every space: COL C-1, F-1, I-1, G-1, E-1 in `AX\OBJECT_COLLAPSE_v0.1.md`); on the flavour space, which signed readings a collapse changes (free motion keeps every one: `constant_mode`, `no_conversion`, space-flavour 3.8; yet the neutral kaon turns into its antikaon at zero charge, FL3; S changes by +1 and −1 on the Λ channels, FL4); and whether a collapse keeps lepton number and lepton flavour (not among A3 item 5's totals; C68, insight 71). Register rows R487 KEPT-READING, R105 KE-STATE, R608 NEUTRAL-TURN, R460 ANTI-REVERSAL, R831 OPL-0105, R872 LEPTON-KEPT.

### 0.5 Definitions used throughout (DEFINITION; not load bearing as results)

- **A whole's state on a space.** On each space K_a the wave has the state s_a = (φ_a, ∂_τφ_a) (GEO-X-4, `AX\OBJECT_GEOMETRY_v0.1.md`, line 0.4 of "The object in ten lines"). On every space on file the Form is linear (GEO-X-5: ∂²_τφ = d_a²Δφ): the wave as occupied is a family of independent normal modes i, each with a complex quadrature z_i, |z_i|² its energy E_i, ω_i its frequency and I_i = E_i/ω_i ≥ 0 its action; free motion is z_i(τ) = z_i e^{−iω_iτ} (on K_F: space-flavour 3.2 and 3.3; on every space: GEO-X-20).
- **A reading.** A real function of a state. A reading is **additive** when its value on a wave made of several parts (several modes, or several wholes) is the sum of its values on the parts. Every total that A3 lists is the sum of an additive reading over the wholes of the closed arrangement.
- **A closed turn.** A closed path of the wave's motion or of its Geometry, round which the wave makes trips (the standing-wave axiom's word). Its reading J is the trip's action over 2π (the axiom: A = 2πJ).
- **The three meanings of "keep".** K-TOT: a collapse keeps the **total** of a reading over every whole of the closed arrangement, on every outcome of positive odds (A3's meaning, Collapse row C02). K-WHOLE: a collapse keeps **a whole's own** reading (the whole leaves the collapse with the reading it had). K-FREE: **free motion** keeps a reading (it is the same at every moment of every free solution). The Collapse list's question uses "keep" without saying which; each result below says which.
- **Degree of freedom**, at two places, each a number of independent closed turns: (S) **of the space** [Fix C2]: the number of independent closed turns that label its standing waves: round a closed curve of K_a, or out and back between its two ends; on every space on file it equals the space's dimension d_a (the Geometry's table, approved msg_1067/msg_1070: K_Q 1, K_S 3, K_C 1, K_F 1, K_I 1, K_G 1, K_E 1); (V) **of the wave as occupied**: one per occupied real oscillation (each occupied mode's own orbit is a closed turn of the motion; on K_Q's value plane two, on K_S's complex value two). Step 1 proves one general statement and applies it at both places.

---

## 0.6 Premise table

| Id | Premise | Label | Source | Used in |
|---|---|---|---|---|
| P1 | A3: the complete amount of energy (A3.1), read by each observer in its own units (A3.2), momentum at every moment, three components (A3.4), the totals of the charge J_Q and of the signed baryon number kept in every collapse (A3 item 5) | AXIOM (msg_963) | `AX\A3_AND_P0_v0.6.md` | 1.6, 3, 4 |
| P2 | Registry 2.1: the collapse occurs and obeys conservation; how it works is out of scope | JUST IS | `THINGS_THAT_JUST_ARE.md` v0.8 | everywhere (never its workings) |
| P3 | Registry 2.2: as finely as Granularity allows, no finer than an internal space; it chooses only among the options Granularity passes (msg_919) | JUST IS | registry 2.2 | 3 |
| P4 | Registry 2.3: it happens at all times and carries motion to the next frame; one event acts on the whole history with one label (COL-11); its formal reading ALL-TIMES | JUST IS; ALL-TIMES UNTRACED | registry 2.3; collapse-velocity 3.1 | 2, 4.5 |
| P5 | Registry 2.5: the Collapse acts on each internal space separately (SEPARATE) | JUST IS (msg_1454) | registry 2.5 | 4.4, 4.6 |
| P6 | The standing-wave axiom: one trip multiplies the wave by e^{iA/s} with no loss, A = 2πJ; the wave exists ⟺ e^{2πiJ/s} = 1 ⟺ J ∈ sℤ | AXIOM (msg_1047) | `AX\AXIOM_STANDING_WAVES_v0.5.md` | 1, 3, 5 (R460) |
| P6′ | [Fix C2] ALL-TURNS: the axiom holds on every closed turn the wave makes trips round, and "closed turn" includes the closed paths of the motion (the out-and-back trip between two held ends; each occupied mode's orbit), where the axiom's words say "a closed turn of its Geometry". It takes the D-SPACE side of TRIP-DOMAIN (the axiom's file, its home: which domain is physical is not yet understood, EP-12): D-JOINT tests only the joint turn, K1 (ii) with r = 1, which passes the joint reading whole and leaves D − 1 directions free. msg_865 (HINT) asks for both: "we need a standing wave in all internal dimensions" and "There's a (very unlikely) chance that a pattern in a single dimension or space (a subset of the full standing wave)  can exist if and only iff it's part of a larger standing wave (frequency components cancel in that one wave but are carried by other internal spaces), but it doubt it. But, we need to allow for this idea." | the axiom's words; as a formalization UNTRACED; HINT beside it, msg_865 ("a standing wave in all internal dimensions", "can't interfere with itself in the past and future") | the axiom file; msg_865 | 1 |
| P7 | s = ħ = h/(2π) | OBSERVED, used as the anchor (msg_874); h exact by definition (IMPORT) | AN-1; registry 3.1 | 3 |
| P8 | Each space's Form: the carrier and the linear wave law of the Geometry's table (K_S: GEO-S-1, S³ with g = dη² + cos²η dα² + sin²η dβ²; K_F, K_Q: intervals with held ends; K_C, K_I, K_G, K_E: circles) | UNTRACED (selected; each space page's P1 to P3) | `AX\OBJECT_GEOMETRY_v0.1.md`, its table and Layer 2 | 1, 2 |
| P9 | Free motion keeps each mode's energy (GEO-X-20) | DERIVED on P8 | space-flavour 3.3; GEO-X-20 | 2 |
| P10 | The spectator identity: a collapse that acts on other spaces leaves a space's wave unchanged (COL Q-2, C-2, F-2, I-2, G-2, E-2; none on file for K_S) | FIXED in the library; UNTRACED to the three objects (Collapse list question 15) | `AX\OBJECT_COLLAPSE_v0.1.md` Layer 3 | 1.6, 4.4, 4.6 |
| P11 | ROLLS-OCCUR at the input (C03), under `collapse_keeps_of_conservation` | UNTRACED | C02, C03 | through P1 only |
| P12 | HIST-DIFF, ONE-T (a history's places are differentiable in t; one t for every body) | [Fix C15] UNTRACED (a hypothesis of collapse-velocity 3.2) | collapse-velocity 3.2 | 2 |
| P13 | The odds over the options are a probability measure (any one; the settled odds, C11, are a member) | DERIVED on UNTRACED premises (C11); used only as "some probability measure" | the odds' page; C11 | 2.4, 4.5 |
| P14 | FL2 (tagged yields change with flight time), FL3 (a neutral meson and its antimeson tag turn into each other in flight), FL4 (flavour changes in weak decays and balances in strong and electromagnetic channels), IN3 (particle and antiparticle have equal rest energy), SP2 (two outcomes along any axis) | OBSERVED (the definitions file); the names IMPORT | `AX\ATTRIBUTES_BY_SPACE_v0.1.md` | 1.5, 4 |
| P15 | The catalogue's quark content and tags (Q, B, S of K⁰, K̄⁰, Λ, p, π⁻; lepton numbers) | IMPORT, used as constraints (C63: each census reading is an observation) | the census | 4 |
| P16 | The KamLAND resolved fringe (event numbers OBSERVED; reconstructed energies IMPORT); its value is not on file at full precision | OBSERVED | attr-mixing 3.3 (its a5) | 2.4, 4.5 |
| P17 | The null searches for μ⁺ → e⁺γ and for neutrinoless double-beta decay | OBSERVED (constraints) | C68; bsm-new-particles | 4.6 |
| P18 | REQ-HAPPEN: for some admitted input a collapse has an outcome that differs from it in a reading an observation can read | [Fix C15] HINT (his words, msg_1455: "what is required for anything to happen"); the formal statement is the deriver's, UNTRACED as a formalization | his words | 3 |
| P19 | REQ-CHOICE: for some admitted input a collapse has at least two outcomes of positive odds that differ in such a reading | [Fix C15] HINT (his words, msg_1455: "what would be required for life to choose to do things"; msg_895); the formal statement is the deriver's, UNTRACED as a formalization | his words | 3 |
| P20 | The tag identifications: the neutral tag as the sign pattern of the lines' circulations on K_Q (pattern-flavour P16), as the flavour witness T_mn on K_F (space-flavour 3.8), or as a share on a detector row of two lines (MX-P03) | UNTRACED | pattern-flavour; space-flavour; attr-mixing | 4 |
| P21 | That a strong or electromagnetic channel is a collapse whose part on K_F (and on the tag's space) is the spectator's | UNTRACED (a naming of channels) | — | 4.4 |
| P22 | [Fix C4] Event numbers on a detector row follow the share (MX-P03, MX-P04) | UNTRACED (question 12) | space-flavour | 2.4, 4.5 |
| P23 | [Fix C8] That D (and the reflection of K_F in 4.2 (ii)) does not act on the signed baryon number. Where the signed baryon number is read is not on file (ATTRIBUTES_BY_SPACE row 19: "No single space's reading carries it as derived") | UNTRACED | `AX\ATTRIBUTES_BY_SPACE_v0.1.md`, row 19 | 4.2 |
| M | Mathematics cited: rank and kernel over ℚ; the equality case of the triangle inequality in ℂ; ∫₀^{2π} e^{i(n−m)θ}dθ = 0 for whole n ≠ m; separation of variables on GEO-S-1's carrier (checked, H4) | MATHEMATICS | scripts | 1 to 4 |

## 0.7 Law list (every law met, as a red flag, with its verdict)

| Law or law-like statement | Where it came from | Verdict here |
|---|---|---|
| The conservation of the totals A3 lists | the author's axiom A3 | AXIOM; used only by its list; never extended |
| Each space's wave law (GEO-X-5) and the variational reading of its action | the Forms; "the variation of an action as physics" is IMPORT on every space page | used only through P8 and P9, at their labels; nothing new rests on the variational reading |
| A correspondence between symmetries and kept readings | textbook | NOT USED: every kept reading below is computed directly (checks B1, B2, D1 to D3, E1) |
| An "uncertainty principle" | textbook | NOT USED: Step 2.6 is Fourier mathematics on a closed turn (checks C1 to C3), with its own proof |
| Lepton-number and lepton-flavour conservation | textbook | NOT USED: nothing here gives zero chance to an outcome that changes them (Step 4.6) |
| Event numbers as the squared comparison (MX-P03, MX-P04) | the flavour pages | UNTRACED (Collapse list question 12); named only inside carrier (A) of Step 4.5 |
| The time floor \|Δu\| ≥ (1 − η)\|m\|s/E (COL Q-4; C-5 on colour) | II-M Interface 5 | FIXED in the library, at its label there; used only in Step 3.5, which is not load bearing for any result |

Unreviewed laws and imports that a result rests on: the Forms (P8, UNTRACED) under Steps 1 and 2; the spectator identity (P10, UNTRACED) under 4.4 and 4.6; the tag identifications (P20, UNTRACED) and the naming of channels (P21, UNTRACED) under Step 4; the catalogue tags (P15, IMPORT) as constraints.

---

## 1. Step 1: how many readings, one per degree of freedom, and which

### 1.1 The setting

A wave whose motion lies on a torus of D independent closed turns (one per degree of freedom, at either place of 0.5) has, up to deformation on the torus, the closed turns γ_k, k ∈ ℤ^D: the turn that goes k_i times round the i-th basic turn. Let J_i be the reading of the i-th basic turn (for an occupied mode, J_i = I_i, its action; for a turn of the space, the momentum conjugate to that turn's angle). The reading of γ_k is

  J(γ_k) = Σ_i k_i J_i,  (1.1)

because the action round a closed path on the torus is the sum of the actions of the basic circuits it makes, each taken k_i times. On K_F the two turns on file are γ_(1,1,…,1), the common turn, with reading Q_F = Σ_n I_n, and γ_(1,2,…,N), the free time 2π/ω₁, with reading Σ_n nI_n (space-flavour 3.9 (iii), K-F.2): both are of the form (1.1).

### 1.2 Theorem K1 (the axiom on every closed turn gives one whole reading per degree of freedom) · DERIVED (general: every D ≥ 1, every s > 0, every J ∈ ℝ^D)

(i) J(γ_k) ∈ sℤ for every k ∈ ℤ^D ⟺ J_i ∈ sℤ for each i = 1, …, D.
(ii) If the axiom is applied only to the turns of a set Γ ⊂ ℤ^D, the readings J that pass are exactly those with J(γ) ∈ sℤ for every γ in the subgroup ⟨Γ⟩ that Γ generates, the set s·⟨Γ⟩* (⟨Γ⟩* the dual of ⟨Γ⟩). If ⟨Γ⟩ has rank r < D, this set contains a real family of dimension at least D − r; if ⟨Γ⟩ has rank D and ⟨Γ⟩ ≠ ℤ^D, it contains readings outside sℤ^D. In both cases some basic reading J_i passes every tested turn without being whole.

*Proof.* (i) ⇐: by (1.1), J(γ_k) = Σ k_i J_i, a sum of whole multiples of s with whole coefficients, so in sℤ (check A1, symbolic in D = 4). ⇒: take k = e_i. (ii) The map J ↦ (J(γ))_{γ ∈ a basis of ⟨Γ⟩} is linear from ℝ^D to ℝ^r; its kernel has dimension at least D − r, and adding a kernel vector to a passing J keeps every tested reading. For full rank with ⟨Γ⟩ ≠ ℤ^D: taking duals reverses inclusion, and the dual of a full-rank subgroup of index N > 1 in ℤ^D contains ℤ^D with the same index N, so ⟨Γ⟩* holds a point outside ℤ^D, and s times it passes every tested turn while some basic reading is not whole. Two examples: Γ = {2e₁} passes J₁ = s/2; Γ = {(1, 1), (1, −1)} passes J = (s/2, s/2), since J(1, 1) = s and J(1, −1) = 0 (check A2b). The case of one untested turn: J_D = s/2 multiplies the wave by e^{2πi(1/2)} = −1 on that turn (check A2): by the axiom's own words, a wave that "interferes with itself and cancels". ∎

**What K1 says about the hint.** With ALL-TURNS (P6′ [Fix C2]: the axiom on every closed turn the wave makes trips round, the closed paths of the motion included, where the axiom's words say "a closed turn of its Geometry"; msg_865 beside it as a HINT: "we need a standing wave in all internal dimensions", and its second half: "we need to allow for this idea"), each wave carries exactly D whole readings, one per degree of freedom, and every other turn's reading is a whole combination of them. "One reading per degree of freedom" is then not an extra premise: it is what the axiom gives when it is read on every closed turn. One reading (the number on file for each space) is the axiom applied to one turn; by K1 (ii) it leaves D − 1 directions of readings unconstrained, so it admits waves that, on an untested turn, are not standing waves. [Fix C2] ALL-TURNS takes the D-SPACE side of TRIP-DOMAIN (the axiom's file, its home: which domain is physical is not yet understood, EP-12): D-JOINT tests only the joint turn, K1 (ii) with r = 1, which passes the joint reading whole and leaves D − 1 directions free (check K1-DJOINT of CHECK-KEPT-READINGS: testing only (1, 1, 1) passes (1/3, 1/3, 1/3)).

### 1.3 Theorem K2 (no fewer additive readings tell the admitted waves apart) · DERIVED (general: every D, every k < D)

Let R_1, …, R_k be readings that, on the admitted waves (J ∈ sℤ^D by K1, J_i ≥ 0 where J_i is an action), are whole combinations of the D basic readings: R_j(J) = Σ_i M_{ji}J_i with every M_{ji} whole. Every reading of a closed turn is of this kind, by (1.1), and so is every total that adds over parts made of whole units of the basic readings. [Fix C1] (A reading whose coefficients are independent over the rationals adds over parts and can tell every whole point apart: on K_S's Form the energy of an ℓ = 1 mode and an ℓ = 2 mode, proportional to √3·n₁ + √8·n₂, tells every pair (n₁, n₂) apart. It is the reading of no closed turn. K2 is about the readings of turns.) If k < D, two different admitted waves have equal R_1, …, R_k.

*Proof.* M is a k × D matrix of whole numbers with k < D, so its kernel over ℚ is not zero; clearing the denominators of a nonzero rational kernel vector gives v ∈ ℤ^D, v ≠ 0, Mv = 0 (check A3: 750 matrices, D = 2 to 6; the proof is the rank of M over ℚ, at most k < D). Take n = N(1, …, 1) with N > max_i |v_i|; then n and n + v have every entry ≥ 0, both are admitted (whole, non-negative actions), they differ, and M n = M(n + v). ∎

[Fix C1] So D readings tell every admitted wave apart (the D basic readings themselves do), and no fewer readings with whole or rational coefficients in the basic readings do (every reading of a closed turn, by (1.1), and every total of whole units of them). This holds under every trip domain: every whole point of sℤ^D passes every tested set of turns, so K2's two waves are admitted whatever set is tested. This is the exact sense in which "one reading is not enough" wherever D ≥ 2.

### 1.4 The instance on each space (an instance of K1 and K2; the carriers are the Forms of the Geometry's table, P8, UNTRACED)

**(S) Degrees of freedom of the space: the labels of a standing wave.** Each space's standing waves are labelled by d_a whole numbers, one per independent closed turn of the space's own Geometry:

- **K_S (S³, d = 3).** On GEO-S-1's carrier, z = (cos η e^{iα}, sin η e^{iβ}), the waves e^{i(pα + qβ)}F_k(η) are standing waves of the Laplacian with Δf = −ℓ(ℓ + 2)f, ℓ = |p| + |q| + 2k (check H4, exact, for |p|, |q| ≤ 3 at k = 0 and two cases at k = 1). The α-turn and the β-turn are closed turns of K_S's Geometry, and the axiom on each makes p and q whole (one trip multiplies by e^{2πip}, e^{2πiq}); the η-index k, from the out-and-back trip in η between its two ends (as on the intervals), is the third. **Three degrees of freedom, three whole readings (p, q, k)**: the same three numbers, in another basis, as (j, m, m') with 2j = ℓ (each eigenspace has (2j + 1)² members, told apart by the three labels: check H3). The author's "three" is exactly K_S's number.
- **K_F and K_Q (intervals with held ends, d = 1).** The standing waves are sin(nπξ/L), n ≥ 1 (space-flavour 3.2 (i), `dirichlet_spectrum_interval_goal_closed`): one whole label, the index n (the out-and-back trip with its two held ends).
- **K_C, K_I, K_G, K_E (circles, d = 1).** The turn round the circle makes the winding n whole, with its sign: one signed label. On K_C's marked circle, the candidate "signed single circuit" has values (n + 1/2)s: the turn with a sign (TRIP-SIGN, σ = −1); K1 holds on the shifted set, and no result on file uses σ ≠ 1.
- **M³ (d = 3).** M³ = ℝ³ has no closed turn: the three readings per degree of freedom are the three momenta, and K1 makes none of them whole (nothing to close). A3.4 keeps their three totals.

**(V) Degrees of freedom of the values and of the occupation.** On K_Q the values are a plane: each occupied spatial mode is a two-dimensional oscillation with two readings, the action I and the signed circulation J = det(X, P) (the electric turn of the values' plane, TURN-Q; `electric_turn_action`), with J ≤ H/Ω, the action, exactly as H/Ω − J = |P − μΩ(−y, x)|²/(2μΩ) ≥ 0 shows (check D3; equality on the circular orbit), and −J ≤ H/Ω by the reflection D (check D1). On K_S the value is one complex number: its phase turn adds one reading. On the real-valued spaces each occupied mode adds its action. The occupation readings are the actions of the oscillation turns (K-F.2's two turns on K_F are whole combinations of them, 1.1).

**The table (the attribute's readings per space, with ALL-TURNS):**

| Space | d_a | Readings of the space (S) | Readings of values and occupation (V) | Single readings on file now (all NOT FIXED except Q-1 and S-6) [Fix C13] |
|---|---:|---|---|---|
| K_Q | 1 | index n | per occupied mode: action I, signed circulation J (charge) | Q-1: J_Q (FIXED) |
| K_S | 3 | (p, q, k) ≅ (j, m, m′) | the value's phase action | S-6: "the fixed-lattice theorem on a registered complete GT cycle" (FIXED, on spin A1 to A5) |
| K_C | 1 | signed circuit (shifted by one half on the seam) | action | C-1: five candidates |
| K_F | 1 | index n | action I_n per occupied mode | F-1: index, shares or signed witness |
| K_I | 1 | signed winding | action | I-1: Q, E*/ν or the signed harmonic action |
| K_G | 1 | signed winding | action | G-1: Q_G, E_G/Ω₁ or the signed translation reading |
| K_E | 1 | signed winding | action | E-1: not named |

**What changes in the question "which one".** Under ALL-TURNS the candidates of C-1, F-1, I-1 and G-1 that are readings of closed turns are all whole at once (each is a member of ℤ^D or of ℤ^{d_a}, K1 (i)); the question is no longer which turn is tested. What remains is **which basis of turns names the attribute's readings**, which the axiom's file already assigns to each space's selector ("Which turn reads an attribute ... is part of the space's Form, so it belongs to the space's selector"): NOT YET UNDERSTOOD, and the same question on every space. One consequence on file: TRIP-1's packet on K_I has Q/s = 3/4 and E*/(νs) = 1 (COL I-1). If Q is the reading of a closed turn of that packet's motion, ALL-TURNS does not admit the packet (a trip on that turn multiplies it by e^{2πi·3/4} = −i). If Q is not a turn's reading, nothing follows for it.

### 1.5 What is lost with fewer readings

- By K2, an attribute named by fewer than D readings with whole or rational coefficients [Fix C1] leaves admitted waves that differ and read the same. On K_S, j alone does not tell the projection m, which an analyser separates (SP2, OBSERVED). On a circle, |n| alone loses the sign of the winding, which on K_Q is the sign of the charge (Q2, OBSERVED).
- By K1 (ii), testing fewer turns admits waves whose untested turns carry a fractional reading: waves that, in the axiom's own words, interfere with themselves on those turns.

### 1.6 Which of these readings a collapse keeps, in each meaning of "keep"

- **K-TOT (every collapse, totals).** A collapse keeps the total of the readings A3 lists, and no statement on file adds another: on M3,1, one total per dimension: the complete amount of energy (A3.1, the time direction) and the three components of momentum (A3.4, the three directions of M³): 1 + 3 = 4 = dim M3,1 (check H2); on K_Q, the total circulation J_Q (A3 item 5); the signed baryon number (A3 item 5; no single space's reading carries it, ATTRIBUTES_BY_SPACE row 19). On K_S, the total of the three rotation readings is angular momentum, whose conservation is "to derive" by momentum's logic (C16; SP5, OBSERVED, says spin is angular momentum a rotation can take up). On K_C, K_F, K_I, K_G and K_E, A3 lists no total of their own; their energies are entries of A3.1's complete amount. DERIVED by reading A3's list (P1).
- **K-WHOLE (a collapse that leaves the space a spectator).** With SEPARATE (P5) and the spectator identity (P10), a collapse whose part on K_a is the identity keeps every reading of every whole on K_a, all d_a labels and every value and occupation reading among them (the identity map keeps every function of the state). DERIVED on P5 and P10 (P10 UNTRACED; none on file for K_S).
- **K-FREE (free motion).** Free motion keeps every action I_i (check B1) and, where the frequencies are whole multiples of one, every witness T_mn = z_m^n z̄_n^m (check B2): 2D − 1 readings of the 2D that fix a state on D occupied modes (Step 2.3). DERIVED on P8, P9.

**Result of Step 1.** On a space with D degrees of freedom the attribute is D whole readings, one per independent closed turn, not one (K1 with ALL-TURNS); no fewer readings with whole or rational coefficients [Fix C1] tell its admitted standing waves apart (K2). Per space: K_S three (p, q, k); each of the six one-dimensional spaces one label of the space (an index on the intervals, a signed winding on the circles), with the value and occupation readings of (V) beside it. [Fix C2] On either side of TRIP-DOMAIN the attribute needs D readings (K2, Fix C1); ALL-TURNS is what makes each of them whole. At the place (S), each space's d_a labels are whole by its Form alone (φ_a a function on K_a, GEO-X-4: single-valued round the α- and β-circles of S³ and round each circle, held at the two ends of each interval, regular at the two ends of η), except a seam candidate on K_C (TRIP-SIGN); ALL-TURNS is needed for their values in units of s and for the readings of the place (V). **State:** DERIVED on P6 with the reading P6′ (the axiom's words read on every closed turn; as a formalization UNTRACED, with msg_865 as a HINT) and on the Forms P8 (UNTRACED); the basis of turns that names each space's readings NOT YET UNDERSTOOD (each space's selector). A collapse keeps their totals only where A3 lists them, and keeps every one of them for a whole on a space it leaves a spectator (on P10).

---

## 2. Step 2: the past and the future, and velocity

His words: "We also collape the past and the future so we can encode velocity." Registry 2.3: "It happens at all times, and carries motion to the next frame" (msg_871).

### 2.1 Theorem V1 (an outcome that carries motion holds twice the readings of a moment) · DERIVED (general: every space, every D)

For a wave law of second order in time on K_a (GEO-X-5), and for the places of the bodies on M³ along a history (P12), the readings of one moment (D numbers: the wave's configuration, or the bodies' places) do not fix what follows: for every configuration at a moment and every velocity there is a solution through that configuration with that velocity. Mode by mode on K_a: q_i(0) and q̇_i(0) are free and fix q_i(τ) = q_i(0)cos ω_iτ + (q̇_i(0)/ω_i) sin ω_iτ; on M³ every history through a place at t with any ∂_t x at t (HIST-DIFF) is a history. So an outcome given as the readings of one moment leaves D numbers, the velocity, undetermined, and with them every later moment. An outcome that carries motion to the next frame holds 2D readings per D degrees of freedom: the configuration and its rate, which is the state s_a = (φ_a, ∂_τφ_a) of GEO-X-4, and, on M3,1, each body's place and velocity (collapse-velocity 3.2: v_a(o, t) = ∂_t x_a(o, t) on the drawn history). ∎

This is the mathematics under msg_871's "Otherwise, there's no way to encode motion in the geometry" and under collapse-velocity's table ("options at one moment only: nothing in the outcome carries motion"). On M3,1: per body, three places and three velocities; the velocity is carried and changed at each event by the rate of the move of the drawn history (collapse-velocity 3.4 (i): v_a(o*_N, t) = v_a(o*_0, t) + Σ_n ∂_tδ_{a,n}(t), any successor assignment), while A3.4 keeps its three totals.

### 2.2 What V1 adds to Step 1

[Fix C16] An outcome that carries motion holds 2D numbers per D degrees of freedom (V1): D places and D rates, or, of the same state, D actions and D angles. The angles are what the actions leave open (where along each turn the wave is at a moment; the phases of the occupied modes), and on M3,1 the three velocities of each body. The outcome of a collapse holds both halves.

### 2.3 Theorem V2 (what free motion keeps of the 2D, and what it moves) · DERIVED (general: every D, every set of occupied indices)

Under z_n(τ) = z_n e^{−inωτ} (frequencies whole multiples of one, as on K_F: ω_n = nω₁): every |z_n|² is kept (check B1), and every witness T_mn = z_m^n z̄_n^m is kept (check B2: T(τ) = T(0)e^{−i(nm − mn)ωτ} = T(0)). On D occupied modes the actions give D kept readings and the witnesses D − 1 independent kept relative phases; one combination, the common clock phase, advances. So free motion keeps 2D − 1 of the 2D readings and moves exactly one. What a share on a detector row reads moves: on two lines m ≠ n,

  |b̄_m s_m e^{−imωτ} + b̄_n s_n e^{−inωτ}|² = |b_m s_m|² + |b_n s_n|² + 2 Re(b̄_m s_m b_n s̄_n e^{i(n−m)ωτ})  (2.1)

for every b, s (check B3), which is not constant exactly when b̄_m s_m b_n s̄_n ≠ 0 (space-flavour's card f1; on lines 1 and 2 with s = (1, 1)/√2, b = (1, −1)/√2 it is sin²(ωτ/2), check B4). ∎

### 2.4 Theorem V3 (coherent carriage: what the collapses at all times must keep for a fringe to survive) · DERIVED (general: every probability measure on the options, any number of collapses, no independence assumed)

Let Θ be the change of a relative phase of two shared lines over a stretch of history, as the drawn history gives it: a real function on the options of the collapses over that stretch [Fix C15] (Θ is a real function on the options of the collapses over the stretch; COL-11's "one label", ALL-TIMES, UNTRACED, is not needed). Let the odds be any probability measure P on those options (P13). Then

  |E_P e^{iΘ}| ≤ 1, with equality exactly when Θ takes one value modulo 2π outside a set of options of zero odds (for a finite or enumerable set of options: on every option of positive odds). [Fix C3]  (2.2)

[Fix C4] On each drawn history h let the two lines leave the stretch with amplitudes (a_h, b_h). The share on the detector row at scan phase φ is (|a_h|² + |b_h|²)/2 + Re(ā_h b_h e^{iφ}); averaged over the drawn histories its visibility is 2|E_P[ā b]| ≤ 2E_P|ā b| ≤ E_P(|a|² + |b|²) ≤ 1, and it equals 1 exactly when, outside a set of zero odds, |a_h| = |b_h| = 1/√2 and arg(ā_h b_h) is one value. So full visibility fixes the shares as well as the relative phase on every drawn history; with equal shares on every history it is V·|E_P e^{iΘ}| as before. That event numbers follow the share is MX-P03, MX-P04 (UNTRACED; Collapse list question 12).

*Proof.* |E e^{iΘ}| ≤ E|e^{iΘ}| = 1. Equality in the triangle inequality for a sum or integral of complex numbers holds exactly when [Fix C3] e^{iΘ} is one value outside a set of options of zero odds (for a finite or enumerable set of options: on every option of positive odds, that is, all of them with positive odds point the same way); this is the exact equality case of |∫e^{iΘ}dP| ≤ 1. For odds with no single option of positive odds (uniform odds on an interval) the condition "on every option of positive odds" is empty and so says nothing: Θ = 2πu/3 under uniform odds gives |E e^{iΘ}| = sin(π/3)/(π/3) = 3√3/(2π) < 1 (check V3-measure of CHECK-KEPT-READINGS). For two options with odds p₁ + p₂ = 1: 1 − |E e^{iΘ}|² = 2p₁(1 − p₁)(1 − cos(a₁ − a₂)) (checks F1, F2), zero exactly when a₁ ≡ a₂ (mod 2π); three options with odds 1/2, 1/3, 1/6 on angles in {0, π/6, π/3, π/2}: |E e^{iΘ}| = 1 exactly when the three agree (check F3). ∎

**Consequence for the past and the future on an internal space.** Wherever a fringe is observed at full visibility over a stretch (FL2; the KamLAND resolved fringe, P16, whose value is not on file at full precision), the collapses at all times over that stretch (registry 2.3) leave the change of the relative phase of the shared lines **one value on every drawn history** [Fix C4: full visibility fixes the shares as well as the relative phase on every drawn history, outside a set of zero odds; that event numbers follow the share is P22, MX-P03, MX-P04, UNTRACED, Collapse list question 12]: they carry the internal phases as one orbit, the internal counterpart of carrying velocity on M3,1. Where the observed visibility is below the free one, V3 bounds the spread: |E e^{iΘ}| = V_obs/V. This says what is needed of the Collapse, not how it selects.

**A single value on every history, for the prepared input, cannot be told from a motion.** [Fix C5] Where a fringe is observed at full visibility, the collapses over the stretch leave the two lines' state (both shares and the relative phase, up to one common phase) one value on every drawn history, outside a set of zero odds, for the prepared input. On that input they cannot be told from a motion between collapses. So a change of a reading in flight that leaves a fringe at full visibility cannot be told, on that input, from a motion (free, or a coupling between lines), and is never carried by a draw among outcomes of different relative phase.

### 2.5 Theorem V4 (on a closed turn, a whole reading and its angle are not both sharp) · DERIVED (general: every square-integrable wave on a turn)

For ψ(θ) = Σ_n c_n e^{inθ} on a closed turn, Σ|c_n|² = 1, the first circular moment of its density is m₁ = (1/2π)∫|ψ|²e^{iθ}dθ = Σ_n c_n c̄_{n+1} [Fix C6]. (i) One occupied whole value: m₁ = 0, no angle reading (check C1). (ii) An angle reading, m₁ ≠ 0, needs two adjacent whole values occupied (two values two apart give m₁ = 0, check C3; two adjacent at equal shares give |m₁| = 1/2, check C2). (iii) |m₁| < 1 for every square-integrable wave: |m₁| ≤ ∫|ψ|²/2π = 1, with equality only if the density sat at one angle, which no square-integrable density does. ∎

So a standing wave whose D whole readings are all sharp has none of its D angles sharp: the past-and-future half is carried by blends (shares and relative phases of two or more lines; for the first moment, two adjacent lines) [Fix C6], never by a pure pattern. On M³, which has no closed turn, the same holds with Fourier's transform on ℝ³ in place of the series (no wave has a sharp momentum and a sharp place); nothing below rests on that sentence.

**Result of Step 2.** For motion to be carried, an outcome holds 2D readings per D degrees of freedom (V1): on M3,1 each body's place and velocity, on each internal space the D whole readings and the D angles. Free motion keeps 2D − 1 of them and moves the common clock phase (V2). Across successive collapses, wherever a fringe is observed at full visibility, the collapses keep the change of the internal relative phase one value on every drawn history (V3): the internal form of "carries motion to the next frame". A pure pattern holds its D whole readings sharp and no angle (V4). **State:** DERIVED; V1 on P8 and P12, V2 on P8 and P9, V3 on P13 (any odds) and, for its observed visibility, P22 (question 12) [Fix C15, Fix C4], with P14 and P16 as the observations it is read against, V4 mathematics.

---

## 3. Step 3: what the physics requires for anything to happen, and for a choice

Named requirements (HINT, msg_1455): **REQ-HAPPEN** (P18) and **REQ-CHOICE** (P19). Let A be the admitted states (Granularity's pass: the standing-wave axiom on every space in its domain), K a set of readings a collapse keeps (in the meaning K-TOT or K-WHOLE), and O(s) ⊆ {s′ ∈ A : R(s′) = R(s) for every R ∈ K} the options of positive odds from the input s (registry 2.2: only options Granularity provides; registry 2.1 with A3: every kept total kept).

### 3.1 Theorem H1 · DERIVED (general)

If K tells apart every two admitted states (K(s′) = K(s), s, s′ ∈ A ⟹ s′ = s), then O(s) ⊆ {s} for every s: no collapse changes anything. So REQ-HAPPEN requires that the kept readings do not tell apart every admitted state. ∎

### 3.2 Theorem H2 · DERIVED (general: every arrangement of N ≥ 2 wholes, every additive reading)

(i) The totals A3 keeps do not tell apart the admitted states of any arrangement of N ≥ 2 wholes on a space where a whole unit of an additive reading can move from one whole to another: if whole 1 reads n₁ + e and whole 2 reads n₂ − e, the total n₁ + n₂ is the same for every whole e. So A3's kept set meets REQ-HAPPEN wherever two wholes share a space, and in every admitted decay (one whole into two with the totals shared).
(ii) The strongest reading of the hint, "every collapse keeps every reading of Step 1 of every whole on every space" (K-WHOLE everywhere), tells apart every whole's admitted labels (K2 with all D readings kept), so it leaves only the angles to change: no label of any whole could change in any collapse, so no decay into wholes of other labels and no exchange of a unit between wholes. FL4 (OBSERVED: S changes by +1 and −1 on the Λ channels, check G3) excludes it on K_F, on the identification of the catalogue's tags as K_F's readings (P15, P20). ∎

So both REQ-HAPPEN and the observation FL4 say the same thing about Step 1's readings: a collapse keeps them as totals at most, not whole by whole on a space it acts on. Without REQ-HAPPEN, (ii) still follows from FL4 alone.

### 3.3 Theorem C1 (Planck's constant spaces the options) · DERIVED (general: every space, every energy window)

REQ-CHOICE requires a fibre of K over A with at least two members of positive odds. With the whole readings of K1 (s = ħ, P7), two options that differ in a whole reading differ by at least ħ in it; between them nothing is admitted. In every window of energy the options' whole readings are finitely many [Fix C7]: on K_F, at a matched action J per index and a ceiling E_b, the ceiling admits ⌊E_b/(ω₁J)⌋ indices (space-flavour 3.9 (v), `f_matched_ceiling`); on every space, a set of whole points of sℤ^D in a bounded region is finite. Without the unit (formally s → 0) the readings would be continuous (K1 (ii) with nothing tested) and every fibre a continuum, so no option would stand apart from its neighbours. **[Fix C7] With Planck's constant, every choice of a whole reading is a choice among values set apart by at least one unit ħ, finitely many in any window of energy; where on M3,1 and where along its turns the outcome lands (C2 (c)) are not whole readings, and C1 says nothing of their spacing.** ∎

### 3.4 Theorem C2 (where a collapse that keeps every total still has room) · DERIVED (general)

By V4 the kept whole readings never fix the angles: for a pure pattern the angles are not readings at all, and for a blend they are carried as shares and relative phases. So every collapse that keeps every A3 total leaves open (a) how the totals are shared among wholes (H2 (i)), (b) the readings of Step 1 that A3 does not list (on K_C, K_F, K_I, K_G, K_E, and lepton number, Step 4), and (c) where on M3,1 and where along its turns the outcome lands. The odds act on exactly these (C11); the kept totals are never among what is drawn. ∎

### 3.5 The room in time (on file; not load bearing here)

COL Q-4 (FIXED in the library; II-M Interface 5): on K_Q a change of m whole units registered at threshold η within Δu needs |Δu| ≥ (1 − η)|m|s/E; COL C-5 gives the colour form. So within Δu, on a space with energy E, at most ⌊E|Δu|/((1 − η)ħ)⌋ units can change. On the other spaces the floor's form is NOT FIXED (F-5, I-6: no common floor on the unrestricted family).

### 3.6 What each requirement gives, with it and without it

| | With it | Without it |
|---|---|---|
| REQ-HAPPEN | K must not tell apart every admitted state (H1); met by A3's kept set wherever two wholes share a space or a decay is admitted (H2 (i)); excludes "every reading of every whole kept in every collapse" (H2 (ii)) | H2 (ii) still follows from FL4 (OBSERVED); nothing else changes |
| REQ-CHOICE | a fibre with two or more admitted options of positive odds; with ħ they are set apart by at least one unit and finitely many per window (C1); the room is (a) to (c) of C2 | C1 and C2 stand as mathematics; nothing in Steps 1, 2 and 4 uses REQ-CHOICE |

Neither requirement is load bearing for any result of Steps 1, 2 or 4: each is met by the kept set that the axiom, A3 and the observations already give. That is a finding in the direction of his guiding principle: the kept set the mathematics gives leaves room for a collapse to change something and to choose among separated options, and Planck's constant is the spacing of that room. Nothing here says what does the choosing; LIFE-1 stays on hold (msg_899).

---

## 4. Step 4: flavour, lepton number and lepton flavour

### 4.1 What is on file

Free motion, and the coupled motion EQP4 at any time-dependent rates, keeps each line's signed circulation (`constant_mode`; `no_conversion`; `opposite_tag_unreachable`, `LEAN\patterns\quarks\Quarks\Strange\ChargeCoupling.lean`), every separable motion keeps each J_n (attr-mixing c1), and free motion keeps every flavour witness T_mn (space-flavour 3.8, f2). So, as built, no motion between collapses turns a kept sign. The alarm on file (space-flavour 3.8 and 7.3 n6; quark-strange c7; pattern-flavour candidate 1; Collapse row C41): FL3 (OBSERVED) has no carrier. Two carriers stand on file beside it: a coupled motion that interchanges two modal states while keeping the total circulation (`two_mode_exchange`, `two_mode_circulation_conserved`, `Patterns/Analysis/Flavour.lean`), and an instantaneous reading that changes in flight (attr-mixing 3.4: "a linearly polarized neutral wave reaches its reflected state after half a period, with every J_n zero throughout").

### 4.2 Theorem F1 (A3's totals allow a neutral tag to turn, and exclude it for a charged whole) · DERIVED (general: every whole on K_Q, every number of lines; every whole on K_F)

(i) **On K_Q.** Let a whole have lines (X_n, P_n) ∈ ℝ² × ℝ², n in any finite set, with energies H_n = |P_n|²/(2μ) + μΩ_n²|X_n|²/2 and circulations J_n = det(X_n, P_n). The reflection of the values' plane, D(x, y) = (x, −y) applied to X_n and P_n, keeps every H_n and every action and sends every J_n to −J_n (check D1); the reversal of the rates, P ↦ −P, does the same (check D2). The total J_Q = Σ_n J_n goes to −J_Q. [Fix C8] So D keeps the charge total **exactly when J_Q = 0**: the whole is neutral (check D4: lines (+1/3, −1/3) go to (−1/3, +1/3), total 0 kept); and D keeps every A3 total of the whole (the charge J_Q, the energy entry Σ_n H_n; with SEPARATE it does not act on M3,1, so the momentum; the signed baryon number) exactly when J_Q = 0 and D keeps the signed baryon number. Where the signed baryon number is read is not on file (ATTRIBUTES_BY_SPACE row 19: "No single space's reading carries it as derived"); that D (and the reflection of K_F in (ii)) does not act on it is a premise, UNTRACED (P23). For a charged whole (J_Q ≠ 0) the reflection changes the charge, and A3 item 5 excludes it (check D5).
(ii) **On K_F.** The reflection ξ ↦ L_F − ξ multiplies the n-th quadrature by ε_n = (−1)^{n+1}; it keeps every E_n and multiplies T_mn by ε_m^n ε_n^m = (−1)^{m+n} (check E1; the exponent n(m + 1) + m(n + 1) differs from m + n by 2mn). K_F carries no A3 total of its own besides its energy entry, so A3 never excludes this reversal [Fix C8: on P23; that the reflection of K_F does not act on the signed baryon number is a premise, UNTRACED].
(iii) **The kaon pair, as a constraint** (P15): K⁰ = d s̄ and K̄⁰ = s d̄ both read Q = 0 and B = 0, with S = +1 and −1 (check G1); the turn K⁰ → K̄⁰ keeps every A3 item 5 total and changes S by −2 (check G2), and the two have equal rest energy (IN3, OBSERVED), so A3.1 and A3.4 are kept too.
(iv) [Fix C8] The turn of a whole into its catalogue partner (every line and every tag reversed, P15) keeps A3 item 5's totals exactly when Q = 0 and B = 0: A3 allows it for K⁰, D⁰, B⁰ and B_s⁰, the neutral mesons of FL3's wording, and excludes it for every whole with Q ≠ 0 and for every neutral whole with B ≠ 0 (n, Λ, Ξ⁰: B from 1 to −1). ∎

So the kept totals do not stand against FL3: A3 allows the turn exactly where FL3's wording places it, at zero charge and zero baryon number, and excludes it for every charged whole and every neutral baryon [Fix C8]. **The FL3 alarm does not sit on the kept set.**

### 4.3 Theorem F2 (if every reading of Step 1 were kept by every collapse) · DERIVED

If every collapse kept, whole by whole, every signed reading of K_Q and K_F (each J_n, each T_mn, each index), no flavour tag could change in any collapse (`no_conversion`: an occupied reading J ≠ 0 kept is never −J). FL4 (OBSERVED) and the Λ channels (Λ → pπ⁻ keeps Q (0 → 0) and B (1 → 1) and changes S from −1 to 0: check G3) exclude this on the identification of the tags as those readings (P20); otherwise the tags are not those readings, the on-file alternative of DECAY-C2's G5 (`TotalsKept.lean`, its header). With A3's list (P1), S, C and B′ are not kept totals, and a collapse that acts on the tag's space may change them. ∎

### 4.4 Theorem F3 (OPL-0105: a strong or electromagnetic channel keeps signed flavour) · DERIVED on SEPARATE, the spectator identity and the naming of channels

A collapse whose part on K_F (and on the space that holds the tag) is the identity keeps every signed flavour reading there, of every whole (the identity keeps every function of the state). With SEPARATE (P5, JUST IS) and the spectator identity A_F = 1 (COL F-2, P10, FIXED, UNTRACED), [Fix C9] a strong or electromagnetic channel keeps S, C and B′, and its daughters carry their parent's flavour totals, **if** such a channel is a collapse whose part on K_F (and on the space that holds the tag) is the spectator's (P21, UNTRACED). The converse is not derived, and it fails as mathematics: a part that multiplies every quadrature by a positive r ≠ 1 keeps the sign of every T_mn and every J_n and is not the identity. If each quark line of the catalogue occupies K_F, P21 cannot hold for a channel that adds or removes a line pair (K*⁺ → K⁰π⁺ adds d d̄ and keeps S; π⁰ → γγ, CL3, removes every line): for those channels F3 does not carry OPL-0105, and what keeps S, C and B′ there (a part on K_F that is not the identity and keeps the signed totals) is not yet understood. ∎ This is register row OPL-0105 (R831) at that strength: on every daughter-sum identification of a parent's flavour, as bsm-pattern states it [Fix C9: OPL-0105's derivation through F3 reaches fewer channels than "on every daughter-sum identification": not the channels that add or remove a line pair, if each line occupies K_F].

### 4.5 Theorem F4 (the tag in flight: which carrier the past and the future leave) · DERIVED on V3, f1 and the observations

Two carriers can turn a tag over a flight:
- **(A) the beat of two lines.** Free motion with two shared lines changes the share on a detector row at the beat rate (2.1; space-flavour's f1, to come; `two_line_fringe` SPECIFIC on file), and the registering collapse at the end draws the tag with the share's odds (event numbers as the squared comparison, MX-P03, MX-P04, UNTRACED). The tag is then a reading of the angle half (Step 2.2), and every kept reading (each J_n, each T_mn) stays as it was: no alarm.
- **(B) collapses in flight that turn a kept sign.** By V3, wherever the tagged yields show a fringe at full visibility (FL2, P16), the change of the relative phase over the flight is one value on every drawn history, [Fix C5] so, for the prepared input, the collapses in flight leave one two-line state on every drawn history: on that input, not a draw. A turn of a kept sign carried this way cannot be told, on that input, from a coupling between lines (the class of `two_mode_exchange`, outside attr-mixing c1's separable class). A draw in flight among outcomes of different relative phase lowers the visibility by the factor |E e^{iΘ}| < 1. ∎

**Where the FL3 alarm now sits.** Not on the kept totals (F1), and not on a draw in flight where a fringe is observed at full visibility (F4 (B)). It sits on the identification of the tag (P20): a two-line share (carrier A, which needs two lines with different frequencies), or the sign of a kept reading turned by a coupling between lines. Register row R608 already names these two ("a coupling between modes on the space that holds the sign ..., or the Collapse on that space"); F4 narrows its second half to collapses in flight that leave one two-line state on every drawn history for each prepared input whose fringe is at full visibility [Fix C5].

### 4.6 Lepton number and lepton flavour

**Theorem L1** · DERIVED by A3's list (general: every nucleus (Z, A)). Neutrinoless double-beta decay, (Z, A) → (Z + 2, A) + 2e⁻, keeps the charge and the baryon number for every Z and A and changes the lepton number by 2 (check G4) [Fix C10]; A3.1 keeps the complete amount of energy only where the parent's amount covers the rest energies of the daughters (in one observer's units, A3.2), so for the other nuclei A3.1 gives it zero chance; μ⁺ → e⁺γ keeps the charge, the baryon number and the lepton number and changes L_μ and L_e by +1 and −1 (check G5). Both keep every A3 total wherever A3.1 is met, so A3 gives neither a zero chance there [Fix C10]: Collapse row C68 and insight 71 confirmed at full strength. The null searches (P17) constrain the odds; by `no_uniform_exposure` (public, GENERAL) a null search excludes a family only with a positive lower bound on its detectable rates, and none is on file (insight 70).

**Theorem L2** · DERIVED on SEPARATE and the spectator identity, conditional. If lepton number, or a lepton flavour, is the total of an additive reading of one space, every collapse that leaves that space a spectator keeps it (4.4's argument), and free motion keeps it if it is an action or a witness (V2). The neutrinos' flavour change in flight (the KamLAND fringe) is then carrier (A) of 4.5: a share of two lines, with V3 asking the collapses in flight to carry the relative phase as one value. Which space and which reading carry lepton number and lepton flavour: **NOT YET UNDERSTOOD** (no reading as built: ATTRIBUTES_BY_SPACE section 3, row 20, "Constraints on events; none printed"). Whether a collapse that acts on that space keeps their totals: NOT YET UNDERSTOOD (A3 does not list them; no law is proposed).

Searched (catalog, `tools\catalog_search.py --line`): "which space carries lepton number reading"; nearest: MSG:670 (the author's request of 27 November 2026 that the reconstruction check whether the leptons need a new space; "I don't think additional attributes are needed"), `lepton_ratio` (numerics), ATTRIBUTES_BY_SPACE row 20. None gives a reading.

---

## 5. Step 5: what follows for question 3 and the six register rows

### 5.1 The answer to question 3, space by space

| Space | The attribute's readings (Step 1) | Kept as totals by every collapse (K-TOT) | Kept whole by whole when the space is a spectator (K-WHOLE) | Kept by free motion (K-FREE) | Velocity half (Step 2) |
|---|---|---|---|---|---|
| M3,1 | 3 momenta + energy (no closed turn on M³) | energy (A3.1), 3 momenta (A3.4): one per dimension | — | — | each body's 3 velocities, carried and changed by the moves (collapse-velocity 3.4) |
| K_Q | index n; per mode action I and circulation J | J_Q (A3 item 5) | all (Q-2) | each I_n, each J_n | relative phases of lines |
| K_S | (p, q, k) ≅ (j, m, m′): three | angular momentum, to derive (C16) | no spectator row on file | each action | phases |
| K_C | signed circuit; action | none listed | all (C-2) | each single-harmonic energy | phases |
| K_F | index n; action I_n | none listed (energy entry only) | all (F-2) | each E_n, each T_mn | relative phases: the fringe (V3) |
| K_I | signed winding; action | none listed (energy entry only) | all (I-2) | each action | phases |
| K_G | signed winding; action | none listed | all (G-2) | each action | phases |
| K_E | signed winding; action | none listed | all (E-2) | each action | phases |

### 5.2 The register rows

| Row | What this derivation gives | Premises (labels) | State |
|---|---|---|---|
| R487 KEPT-READING | The attribute is d_a whole readings per space (one per independent closed turn; K_S three, the others one label each, with the value and occupation readings), and no fewer readings with whole or rational coefficients [Fix C1] tell its admitted waves apart (K1, K2). "Which one" becomes "which basis of turns", each space's selector's. Kept: as totals where A3 lists them; whole by whole on spectator spaces; by free motion, 2D − 1 of the 2D. Its clause "between collapses no drive acts on a wave": wherever a fringe is observed at full visibility, the collapses over the stretch act as one map on every drawn history (V3), a constraint, not a derivation of that clause. | P6 (AXIOM) with P6′ (UNTRACED as a formalization; HINT msg_865); P8 (UNTRACED); P1 (AXIOM); P5 (JUST IS); P10 (UNTRACED) | DERIVED on the named premises; the basis of turns on each space NOT YET UNDERSTOOD (missing: each space's selector) |
| R105 KE-STATE | K_E's instance: a signed winding and an action. If the reversal of a charge acts on K_E as the reflection of its circle, it keeps every action and reverses every signed winding (as D does on a value plane, D1, D2), so the states it keeps (up to phase) are those with c_{−n} = λc_n for every n, |λ| = 1; each of them has zero signed winding, and not every state of zero signed winding is kept (c₂ = √(1/3), c_{−1} = √(2/3)); among pure patterns, only n = 0 [Fix C12]; ALL-TURNS admits either candidate (the stationary point, or a state the reversal keeps) exactly when its turn readings are whole. | P6, P6′, P8 | NOT YET UNDERSTOOD which state a whole holds (missing: E-1's comparison, unit and domain for complete receiver waves) |
| R608 NEUTRAL-TURN | A3 allows the turn exactly at Q = 0 and B = 0 and excludes it for every charged whole and every neutral baryon (F1) [Fix C8]; a draw in flight is excluded where a fringe is observed at full visibility, for that input (F4 (B), V3) [Fix C5]; what is left: the tag as a two-line share, or a coupling between lines. | P1, P5, P13, P14, P16, P20 (UNTRACED) | DERIVED for the kept totals and for the draw in flight; the tag's identification NOT YET UNDERSTOOD |
| R460 ANTI-REVERSAL | Of the readings of the antiparticle, any whose turn reading is iJ with J real and nonzero fails the standing-wave admission on that turn: one trip multiplies the wave by e^{−2πJ/s}, of modulus not 1 (check I1) [Fix C11]: for J > 0 the trips lose size (`no_wave_of_lossy`, which needs ‖u‖ < 1); for J < 0 they gain size, and the average over N trips, (u^N − 1)/(N(u − 1)), grows without bound, so EXIST-READING's nonzero limit fails (no Lean lemma on file for the gain; a card if a page claims it); independent of QUADRATIC-READOUT. The reflection D and the reversal of the rates give the same pure pattern, (−q, +E) (D1, D2, V4: a pure pattern has no angle to tell them apart), so the past-and-future half does not split the reversal of a pure pattern. [Fix C14] The row names observations that could decide among the remaining readings: IN3 (equal rest energies) and the fall of antihydrogen. | P6, P8 | DERIVED for the lossy readings; which of the remaining readings is physical NOT YET UNDERSTOOD (attr-antiparticle 3.4) |
| R831 OPL-0105 | F3: kept if the channel's collapse leaves K_F a spectator; P21 cannot hold for channels that add or remove a line pair, if each line occupies K_F [Fix C9]. | P5 (JUST IS), P10 (UNTRACED), P21 (UNTRACED) | DERIVED on the named premises |
| R872 LEPTON-KEPT | L1: A3 gives no zero chance to outcomes that change only lepton number or lepton flavour (G4, G5); L2: kept by every spectator collapse and by free motion if each is an additive reading of one space; the null searches constrain the odds. | P1, P5, P10, P15, P17 | DERIVED (L1); NOT YET UNDERSTOOD which space carries them and whether a collapse acting on it keeps their totals |

### 5.3 What question 3 now waits on

1. **Each space's selector:** which basis of closed turns names the attribute's d_a readings (the standing-wave axiom's file assigns it to the selector; the same question on K_C, K_F, K_I, K_G, K_E and on K_S's analyser axis). A task for the mathematics on each Form.
2. **The formal reading ALL-TURNS** of the axiom (P6′): its words read on every closed turn the wave makes trips round, the closed paths of the motion included, where the axiom's words say "a closed turn of its Geometry" [Fix C2], with msg_865 beside them (both halves, 0.2); as a formalization UNTRACED. If it is read on one turn only, Step 1 falls back to one reading per space and K1 (ii) lists what that admits. [Fix C14] ALL-TURNS takes the D-SPACE side of TRIP-DOMAIN (EP-12, not yet understood; "The science can tell us", msg_865).
3. **The spectator identity** (P10) traced to the three objects: Collapse list question 15; F3, L2 and K-WHOLE rest on it. [Fix C14] Registry 2.5 (SEPARATE) does not give it: a part on K_a that reads only K_a's block need not be the identity (a fixed phase, or any other map of the block, meets 2.5). With registry 2.2 (the Collapse chooses only among the options Granularity provides), the spectator identity holds on K_a exactly when the options passed on K_a are its input alone; that statement is not yet understood (question 15).
4. **The tags' identification** (P20): a two-line share or the sign of a kept reading; the decisive observation is the tagged yield against flight time at full visibility (a fringe) for each neutral pair, read beside the kept totals.
5. **The reading of lepton number and lepton flavour on the spaces** (none as built).
6. [Fix C14] **ROLLS-OCCUR** (Collapse list question 4; register R487 names it as missing): K-TOT rests on it through `collapse_keeps_of_conservation` (P11).
7. [Fix C14] **ATTACH and PERSISTENCE** (question 11; it names R487).
8. [Fix C14] **No drive between collapses** (question 19; it names R487): R487's second clause. V3 gives a constraint where a fringe is at full visibility (Fix C4, Fix C5), not that clause.
9. [Fix C14] **Event numbers from the squared comparison** (question 12): V3's observed visibility (Fix C4) and carrier (A) of 4.5.

### 5.4 Alarms against the author's words

None found against his words. One reading of his hint is excluded by an observation, and is listed so that the reading he meant is not lost: if "If there are three degrees of freedom, I think we need three reading" were read as "every collapse keeps all of them, whole by whole, on every space", FL4 (OBSERVED, through the catalogue's tags, IMPORT) excludes it on K_F (H2 (ii), F2). Read as "the attribute is three readings" (the words as written: "we need three reading"), it is what K1 derives.

---

## 6. Lean cards (statements only) and the minimum-chain audit (standing addition of 6 December 2026, msg_1441)

| Card | Statement | Claim it serves | Verdict |
|---|---|---|---|
| KR-1 `whole_on_every_turn_iff_basis` | For every D, s ≠ 0, J : Fin D → ℝ: (∀ k : Fin D → ℤ, Σ k_i J_i ∈ zmultiples s) ↔ ∀ i, J_i ∈ zmultiples s | K1 (i) | ONE-LINE: `AddSubgroup.zmultiples` is closed under whole combinations (Mathlib `AddSubgroup.sum_mem`, `zsmul_mem`) and k = e_i (`Pi.single`) |
| KR-2 `exists_int_kernel_of_lt` | For every k < D and every integer matrix M : Matrix (Fin k) (Fin D) ℤ, ∃ v ≠ 0, M.mulVec v = 0 | K2 | ONE-LINE: Mathlib `LinearMap.ker_ne_bot_of_finrank_lt` over ℚ, then a common denominator; no new general proof |
| KR-3 `norm_expect_exp_eq_one_iff` | For every finite option set, odds p ≥ 0 with Σ p = 1, angles a: ‖Σ p_o e^{i a_o}‖ = 1 ↔ e^{i a_o} is one value on every o with p_o > 0 | V3 (its equality case, [Fix C3]: one value outside a set of options of zero odds; for a finite or enumerable set of options, on every option of positive odds), and through it F4 (B) and R608 | WRITE: a stated claim needs it and no theorem on file carries it (catalog searched: "collapse in flight must keep relative phase for the fringe to survive"; nearest `flight_phase`, `flight_inverse`, `flight_high_speed`, none on coherence). Pure mathematics (strict convexity of the norm on ℂ): a Codex task by the division's test |
| KR-4 `reflection_keeps_energy_reverses_circulation` | For every finite family of lines on ℝ² × ℝ²: H_n(D·) = H_n, J_n(D·) = −J_n; Σ J_n(D·) = Σ J_n ↔ Σ J_n = 0 | F1 (i) | NOT NEEDED as its own card: it is attr-mixing's card c2 `fixed_energy_path_to_partner` (to come), whose D is this reflection; add the total's clause there |
| KR-5 `first_moment_single_mode` | m₁ = Σ c̄_n c_{n+1}; one occupied value gives m₁ = 0 | V4 | NOT NEEDED: V4 serves Step 3 (C2), which no page claims yet |
| KR-6 `witness_kept` | T_mn kept by z_n ↦ z_n e^{−inωτ} | V2 | ALREADY: space-flavour's card f2 `flavour_timing_invariant` (to come; `phase_witness_constant` its specific instance on file) |

[Fix C18] The card KR-3 is stated for finite option sets; V3 is claimed for every probability measure. Either the card says "finite" and the general case stays mathematics in words, or the card's statement takes Fix C3's form (P-almost every option). No verdict changes (WRITE stands for the finite statement).

G8 report: new general statements derived in words: K1, K2, V1 to V4, H1, H2, C1, C2, F1 to F4, L1, L2 (N in words: 17; Lean WRITE: 1); specific proofs S = 0; worked examples W = 0 (the channel lines of checks G1 to G5 are census constraints read through A3's list, C63); toy calculations T = 1 (below).

---

> **TOY CALCULATION (not load bearing).** Values as written; not computed at full precision (msg_1450); it illustrates V3 and carries nothing. A tag that jumps between two values at a rate λ, with even odds each way, has the share P_jump(t) = (1 − e^{−2λt})/2, whose derivative λe^{−2λt} is positive at every t (check T1): it rises to 1/2 and never returns. The beat of two lines at equal shares, P_beat(t) = sin²(ωt/2), returns to 0 at t = 2π/ω (check T2). A fringe is the beat's shape, never the jump's.

---

## 7. The list of unfounded objections, each with the place that answers it (for the checker; standing addition of 6 December 2026, 00:13 PST)

1. "One reading per degree of freedom is the author's premise, imposed." Answered by 1.2: it is what the standing-wave axiom gives on every closed turn (K1), and K2 shows fewer readings with whole or rational coefficients [Fix C1] cannot tell the waves apart; the hint carries nothing.
2. "The kept readings must include flavour, since flavour is an attribute." Answered by 3.2 (ii) and 4.3: kept whole by whole, no flavour tag could change, which FL4 excludes on the tags' identification; A3 lists no flavour total.
3. "FL3 shows the Collapse changes the tag by a draw in flight." Answered by 2.4 and 4.5 (B): a draw among outcomes of different relative phase lowers the fringe's visibility by |E e^{iΘ}| < 1; at full visibility the change is one value on every history.
4. "Lepton-number conservation forbids neutrinoless double-beta decay." A textbook law; not used (law list). Answered by 4.6 L1: A3's totals are kept by that outcome; nothing on file gives it zero chance.
5. "V4 is the uncertainty principle imported." Answered by 2.5: it is Fourier mathematics on a closed turn with its own proof (checks C1 to C3); no law of quantum mechanics enters.
6. "Strong and electromagnetic channels keep flavour by a symmetry of their interactions." A textbook reading; not used. Answered by 4.4: on SEPARATE and the spectator identity, kept if the channel leaves K_F a spectator; P21 cannot hold for channels that add or remove a line pair, if each line occupies K_F [Fix C9].
7. "The kaon arithmetic is a worked example needing the author's yes." Answered by 6 (G8): the channel lines are census constraints (C63) read through A3's list, not worked examples of a proof.
8. "Agreement with the standard picture (only neutral mesons oscillate) is the result." Answered by 4.2, after [Fix C8]: the restriction comes from A3 item 5's two totals, the charge and the signed baryon number; agreement is not a result.

## 8. For Codex (THEORY_COMMON section 8)

KR-3 (pure mathematics: the equality case of the triangle inequality for a finite convex combination in ℂ), once frozen; the statement is in Section 6. KR-1 and KR-2, if a page asks for them in Lean, are one-line uses of Mathlib. Sources: this file, Section 6; the checks F1 to F3, A1 to A3.

## 9. For the author (plain words)

You were right that one reading is not enough. The standing-wave axiom says a wave exists only if its trips round a closed turn add in step; read on every closed turn the wave makes, it gives exactly one whole number per independent turn, so a space with three degrees of freedom has three whole readings, and no smaller set of readings of closed turns (or of whole combinations of them) can tell its standing waves apart [Fix C1]. On the spin space that is three (on file as three windings and an index); on each of the six one-dimensional spaces it is one label (an index on the intervals, a signed winding on the circles), with the values' own readings beside it. Velocity needs as many again: an outcome holds where things are and how fast they change, and on the internal spaces the "how fast" is the phases. Where a fringe is seen at full strength, the collapses during the flight must carry those phases the same way on every possible history: that is the internal-space version of "carrying motion to the next frame". For anything to happen, the kept readings must leave something open; the conservation totals do (sharing among wholes, the readings they do not list, and where things land), and Planck's constant spaces the open options at least one unit apart. On flavour: the conservation totals allow a neutral kaon to turn into its antikaon and forbid the same turn for any charged particle and for any neutral baryon [Fix C8], which is where the turning is seen; so the old alarm is no longer about what a collapse keeps, but about which reading the tag is. Lepton number is not among the totals your axiom lists, so nothing on file forbids changing it; which space carries it is not yet understood. Nothing here rests on life or choice: both requirements are met by what the mathematics already gives.

---

*Reading done for this derivation (roughly): the Collapse list whole; the registry; the author's msg_1455, 871, 865 (as quoted), 894, 895, 898, 899, 917, 919, 1446, 1454; THEORY_STEP_BRIEFS whole; THEORY_COMMON whole; PHYSICS_RULES; PROOF_GATE's tests; GR_PROMPT sections 4 and 5; A3_AND_P0_v0.6; ATTRIBUTES_BY_SPACE_v0.1; the standing-wave axiom's file (head); OBJECT_GEOMETRY's dimensions table and ten lines; OBJECT_COLLAPSE Layer 3 (electric charge to charge coupling); the `LEDGER_COLLAPSE.md` rows C05, C20, C23, C41, C44, C67, C68; the register rows of question 3; space-flavour Section 3 and 7.10; attr-mixing 3.1 to 3.4; collapse-velocity Section 3; object-collapse SPEC (lines on keeping and SEPARATE); `TotalsKept.lean` (lines 130 to 290); `Strange/ChargeCoupling.lean`; the statements of `two_mode_exchange`, `zero_reversal_rate`, `reflection_reverses_witness`.*

---

## 10. Corrections applied (FIX-KEPT-READINGS, Sun Dec 6 16:57 PST 2026, by `date`)

From `TR\docs\object-collapse\reviews\CHECK-KEPT-READINGS.md`, Section 3: C1 to C18, each in the checker's words where the check places it, marked [Fix Cn]. The text before: `DERIVE-KEPT-READINGS.before_fix.md`, beside this file. Nothing else changed.

- **C1 (NARROWS; with a STRONGER half).** Narrowed, in so many words (rule 9): "no fewer additive readings" becomes "no fewer readings with whole or rational coefficients" (1.3, 1.5, Result of Step 1, R487, Section 7 item 1, Section 9). Why: K2's proof needs a nonzero whole vector in the kernel of M, which exists for rational M and need not for real M; a reading with coefficients independent over the rationals (on K_S's Form, √3·n₁ + √8·n₂) adds over parts and tells every whole point apart, and it is the reading of no closed turn (check K2-real-FINDING). Stronger: K2 holds under every trip domain.
- **C2.** P6′ names the closed paths of the motion and the D-SPACE side of TRIP-DOMAIN, with msg_865's second half; stronger: each space's d_a labels, K_S's three among them, are whole by the Form alone, except a seam candidate on K_C (0.5, 0.6, 1.2, Result of Step 1, 5.3 item 2).
- **C3 (STRONGER).** V3's equality case for every probability measure: one value outside a set of options of zero odds (2.4, (2.2) and its proof; KR-3's claim).
- **C4 (STRONGER; one premise added).** Full visibility fixes the shares too; P22 (event numbers follow the share, UNTRACED, question 12) added (2.4, Consequence, Result of Step 2, 0.6).
- **C5 (NARROWS).** Narrowed, in so many words (rule 9): "one map on every history" becomes "one two-line state on every drawn history for the prepared input", and "is a coupling" becomes "cannot be told, on that input, from a coupling" (2.4, 4.5 (B), Where the FL3 alarm now sits, R608). Why: V3 with C4 constrains the outcome of the stretch for the input that was prepared and observed and says nothing of other inputs; "one map" (one outcome for every input) is more than it carries, and "is a coupling" is an identification it does not make.
- **C6.** m₁ = Σ_n c_n c̄_{n+1} (the conjugate of the sum as written; same modulus, so (i) to (iii) stand); "for the first moment, two adjacent lines" (2.5).
- **C7 (NARROWS).** Narrowed, in so many words (rule 9): "the options are finitely many" becomes "the options' whole readings are finitely many", and the boxed sentence speaks of "every choice of a whole reading" (3.3). Why: C2 (c) of this derivation names where on M3,1 and along the turns the outcome lands as open room; those are not points of sℤ^D, and K1 with P7 says nothing of their spacing.
- **C8 (NARROWS the "allows" half; STRONGER the "excludes" half).** Narrowed, in so many words (rule 9): "A3 allows the turn at zero charge" becomes "at zero charge and zero baryon number" (4.2 (i), (ii), the new (iv), the sentence after F1, R608, Section 7 item 8, Section 9; P23 added). Why: with A3 item 5's second total, the signed baryon number, the turn into the catalogue partner keeps A3 item 5's totals exactly when Q = 0 and B = 0 (check F1-B-FINDING); the old wording allowed it for every neutral whole. Stronger: the exclusion widens to every neutral baryon (n, Λ, Ξ⁰). The result on FL3 is unchanged: FL3 is about neutral mesons.
- **C9 (NARROWS).** Narrowed, in so many words (rule 9): F3's "exactly when" becomes "if", and OPL-0105 through F3 reaches only the channels where P21 can hold (4.4, R831, Section 7 item 6). Why: the converse fails as mathematics (a part that multiplies every quadrature by a positive r ≠ 1 keeps every sign and is not the identity; check F3-converse), and if each quark line occupies K_F, P21 cannot hold for a channel that adds or removes a line pair (K*⁺ → K⁰π⁺; π⁰ → γγ; check F3-P21-FINDING).
- **C10.** L1 names A3.1's condition on the amount of energy (4.6).
- **C11.** R460: J > 0 carried by `no_wave_of_lossy`; J < 0 by EXIST-READING (the average over N trips grows without bound); the result stands for both signs.
- **C12.** R105: the kept states are those with c_{−n} = λc_n.
- **C13.** 1.4's table heading: S-6 is FIXED too.
- **C14.** 5.3 gains items 6 to 9 (questions 4, 11, 19, 12), TRIP-DOMAIN beside item 2, and beside item 3 that registry 2.5 does not give the spectator identity; R460's row names IN3 and the fall of antihydrogen.
- **C15.** Labels: P12 UNTRACED; P18, P19 HINT with the formal statement UNTRACED as a formalization; V3 needs no "one label"; Result of Step 2's state on P13 and P22.
- **C16.** 2.2: 2D numbers per D degrees of freedom (V1); the angles are what the actions leave open.
- **C17.** 0.2 gains msg_865's second half and msg_871's sentence on velocity, word for word from the archive.
- **C18.** The note on card KR-3 (finite statement; WRITE stands).

**Strengthenings, as the check gives them:** K2 under every trip domain (C1); K_S's three whole labels by the Form alone (C2); V3's equality case for every probability measure (C3); full visibility fixes the shares too (C4); the exclusion of F1 widened to the neutral baryons (C8).

**Scripts.** `scripts\kept_readings_checks.py`, unchanged, re-run after the corrections (`python -I -B -X utf8`, Sun Dec 6 16:56 PST 2026): 33 checks, 33 pass, the same lines as `kept_readings_checks.out.txt`. The new computed lines (C1, C3, C4, C6, C7, C8, C9, C11, C12) are carried by the check's script, `reviews\scripts\check_kept_readings.py` (30 of 30 pass, its output file), not by this one: this script checks V4's moments by modulus only (the comment of its section C still carries the conjugate of C6's sum) and names check I1 "a lossy trip" for both signs of J. Neither script was edited (the limits of this fix).

**Places the check does not name, left as written for the deriver's next round:** the heading of 1.3 ("no fewer additive readings"; C1); R487's "act as one map on every drawn history" (C5); card KR-5's sum (C6); 3.6's "finitely many per window" and Section 9's "spaces the open options" (C7); F1's title (C8); R872's L1 line (C10); the law list's "named only inside carrier (A)", now also P22 in 2.4, and its line of unreviewed premises, without P22 and P23 (C4, C8).
