# Candidates from the textbook check of the standing-wave axiom

19 December 2026. Written by Claude (the second checker), from Codex's comparison (`codex_textbook_v0.5/REPLY_textbook.md`) and the second check of it (`SECOND_CHECK_textbook_findings_2026-12-19.md`, this folder), of `STANDING_WAVE_AXIOM_MATH_UNDER_EACH_SENTENCE_v0.5.md`.

**What this is.** A list of candidates for the author: the places where the document's mathematics parts from textbook physics, as the second check confirms them. **Nothing in it has gone into a mapping document** (`ideas.json`, `requirements.json` or any other). **It does not say which side is right.** A difference from textbook physics is not an error of the document, and agreement is not a result. For each place it gives the textbook's premise the difference rests on, and the observation that could decide, with whether that observation is on file. "Only standing waves exist" is an axiom by the author's word; nothing here offers a textbook derivation in its place. General relativity is left out: no item is compared with it.

**The result in one line.** Codex found no textbook statement that the mathematics contradicts as written (16 items: AGREES 12, AGREES IN A SPECIAL CASE 3, THE DOCUMENT STATES NOTHING 1), and the second check confirms that (65 findings: 51 CONFIRMED, 14 PARTLY, none WRONG). The two entries below are differences on readings that the document leaves open.

**One point underlies both entries.** The document gives "the trip's action" A no definition ("A is a given real number", S5, DIFFERENCE), names no trip table of any particular turn, and leaves the set Λ of closed joint trips NOT FIXED (N9a). Each entry is a difference on one reading of these; on another reading it is not a difference. The entries say which reading. Nothing here chooses one.

Textbook places are from memory; none was read at a source.

---

## 1. N4 (with N5a and N6): the factor of a wave round a closed path whose action is ∮p dq

- **The document's statement.** N4 (MODEL PREMISE): a wave ψ that makes a trip of action A satisfies Cψ = e^{iA/s}ψ. N5a (DEFINITION): J = A/(2π). N5b (MODEL PREMISE): s = ħ. N6 (MATHEMATICS): for such a wave, ψ exists for C ⟺ e^{2πiJ/s} = 1 ⟺ J = n·s, n a whole number. **Left not stated:** what A is ("The trip's action" has no definition in this file, S5); N4 "speaks of one wave and its action A".
- **The textbook's statement.** The whole return factor of a wave round a closed cycle γ is exp(i∮_γ p dq/ħ − iπν/2), ν the number of smooth turning points on γ plus twice the number of reflections at a hard wall, so (1/2π)∮_γ p dq = ħ(n + ν/4) (Keller, Ann. Phys. 4, 180 (1958)). Exact cases: a ring, ∮p dq = nh; a box with two hard walls, ∮p dq = nh (n ≥ 1); the oscillator, I(E) = (1/2π)∮p dq = E/ω and E_n = ħω(n + ½), so I(E_n) = ħ(n + ½) exactly (Griffiths and Schroeter, *Introduction to Quantum Mechanics*, 3rd ed., §§2.2–2.4).
- **The exact difference.** On the reading below, for the oscillator's level n, A = 2πħ(n + ½): N4 gives the factor e^{iA/ħ} = −1, the textbook +1; N4 with N6 gives levels nħω above the bottom of the well, the textbook ħω(n + ½); the difference is ħω/2 at every level, and the spacing ħω is the same on both sides. For a ring and a box there is no difference.
- **The reading it bears on.** A = ∮p dq, the closed-path integral (the textbook's action of a cycle, and the dictionary Codex gives at N5a). On the reading in which A is s times the whole return phase, turning-point factors included, it is not a difference.
- **The textbook's premise.** The wave's whole return factor carries e^{−iπ/2} at each smooth turning point and −1 at each hard wall. Kind: a result derived from the Schrödinger equation with H = p²/(2m) + V (a postulate), through the connection of the wave across a turning point (Kramers 1926; Keller 1958); for the oscillator exact, from its levels ħω(n + ½), derived from the same equation.
- **The observation that could decide.** An oscillator's levels measured from the bottom of its well, not their spacings (both sides give the spacing ħω). Instance: the isotope shift of the 0–0 band of two isotopic diatomic molecules, harmonic model on both sides, ρ the square root of the ratio of their reduced masses: textbook ½(ρ − 1)(ω′ − ω″), the reading 0 (both recomputed). The textbook's first such observation: Mulliken, Nature 114, 349 (1924), boron monoxide. **Not on file** (no vibrational isotope shift or zero-point level among the observations on file; "AN-3, one registered vibration: "NOT YET REGISTERED"").
- **Statement or reading.** N4 is the document's MODEL PREMISE; that A is ∮p dq is a reading the document does not make.
- **Verdict.** A difference that stands on the reading named, found in this check; Codex gives the textbook's statement (its B7 and list C, row 3) and draws no difference, rightly for the document as written. It is the earlier run's W2 (the lead's mapping file), still standing in version 0.5 on this reading.

## 2. N1 (with N6, N7a and N9): a part whose factor after one trip round its turn is −1

- **The document's statement.** N1 (DEFINITION): ψ ≠ 0 exists for C when Cψ = ψ. N6: with the factor e^{2πiJ/s}, ψ exists for C ⟺ J = n·s. N7a (DEFINITIONS): each turn alone, u_a = 1 for every a; all turns together, Π_a u_a = 1. N9 (MATHEMATICS): a product wave exists for every T^p with p ∈ Λ ⟺ Π_a u_a^{p_a} = 1 for every p ∈ Λ. N8: with u_a ≠ 1 the wave exists for the joint trip T_aT_b exactly when u_b = conj(u_a). **Left not stated:** the trip table of any named turn; Λ (N9a, NOT FIXED). The model part "that every wave that exists is of this kind (S1, "only")" (`premise.json`) is carried by S1; the mathematics has it as N1 and N9.
- **The textbook's statement.** A rotation by θ multiplies a spin state of reading mħ along its axis by e^{−imθ}; at θ = 2π the factor is (−1)^{2j}: for spin ½, −1 at 2π and +1 at 4π. A spin-½ wave is single-valued on SU(2), the 3-sphere, on which the rotation by 2π is not a closed path and the rotation by 4π is (Sakurai and Napolitano, *Modern Quantum Mechanics*, chapter 3). Half-whole spins occur.
- **The exact difference.** On readings (i) the trip round a spin turn is the rotation by 2π, and (ii) Λ holds that trip alone: the document requires u = 1 (J ∈ sℤ); the textbook's spin-½ part has u = e^{2πi(ħ/2)/ħ} = −1 (J = s/2). With (i) and Λ holding the trip only together with other turns, the part can exist when the other turns' factors multiply to −1 (N8); the document names no such partner, and the textbook's rotation by 2π gives the whole state of a spin-½ body the factor −1.
- **The reading it bears on.** Readings (i) and (ii). On reading (iii), that the closed path of the spin turn is the rotation by 4π, the textbook's factor is +1 and N1 holds for the spin-½ wave: not a difference. Outside this document, `fixing/TO_FIX_v0.1.md` (lines 285 to 286) quotes the candidate object file for the spin turn ("S³, round metric, Haar measure, k = 1, M1"; "the sign of a 2π turn": "g = −1 at 2π, +1 at 4π (on M1; DERIVED)"); the check did not compare that file.
- **The textbook's premise.** A state is fixed only up to a common factor, and rotations act on states through SU(2), the double cover of the rotations; half-whole spins occur. Kind: postulates (with Wigner's theorem on symmetries of states) together with observed half-whole spins.
- **The observation that could decide.** Neutron interferometry with the spin in one arm precessing by an angle θ: the textbook gives an exit signal of period 4π in θ (factor −1 at 2π) (Rauch and others, Phys. Lett. A 54, 425 (1975); Werner, Colella, Overhauser and Eagen, Phys. Rev. Lett. 35, 1053 (1975)). On readings (i) and (ii) the document gives no wave with factor −1 for the 2π trip and states nothing on the period. **Not on file** (O-115 names a neutron interference experiment of 1975 without saying which, NAMED ONLY). On file and read at source: Gerlach and Stern 1922, Phipps and Taylor 1927 (two deflected parts, none undeflected); they do not decide alone, since two whole readings ±s with none at 0 also give two parts.
- **Statement or reading.** Readings (i) and (ii) are not the document's; N1, N6, N7a and N9 are its statements, and Λ is NOT FIXED.
- **Verdict.** A difference found in this check, exact on readings (i) and (ii), none on reading (iii); not in Codex's reply (its lists B and C have no spin).

## Not a difference on the mathematics as written: the earlier run's W1

W1 (the lead's mapping file): N1's Cψ = ψ against "a wave and the same wave times a number of size 1 are one state". In version 0.5, N1 is a definition and the textbook's statement is about states; for Cψ = e^{iθ}ψ, θ not a whole number of turns, both hold together (Codex's list C, row 1). In the textbook a common factor of a whole wave changes nothing observable, so no observation of one whole wave decides; the factor of a part against another part is observed, and that is entry 2.

---

## Mathematics of the document with no textbook counterpart (Codex's list A, as checked)

- "Exists for C" defined by Cψ = ψ for every unitary trip table (N1); the textbook uses the condition for named closed paths.
- One factor e^{iA/s} for the whole wave, with A any real number (N4).
- s = ħ as a premise of this axiom (N5b); the value and its role in the phase have counterparts.
- The two readings of N7a, N8, and the set Λ of N9 and N9a, applied to internal turns (charge, spin, colour).
- Not in this list after the check: N5a (an exact counterpart, J = I with A = ∮p dq); N8 and N9 as mathematics (a molecule near a conical intersection has N8's form with u_a = u_b = −1 on a loop that moves both parts; a nanotube closes only along n a₁ + m a₂, N9 with Λ the multiples of (n, m); a lattice of identifications specifies a periodic space); N3a and N3b (exact counterparts; the mathematics asserts no vanishing).

## Textbook statements the document uses without naming them as the textbook's (Codex's list D, as checked)

- A wave of a finite system as a vector in ℂ^X: section 0.
- The trip table unitary, "with no loss": section 0 and N4a (the textbook's closed-system step).
- Cψ = ψ as the condition on a closed path: N1 (the textbook's single-valued wave).
- The action phase e^{iA/ħ}: N4 with N5b.
- J = A/(2π), the normalization of the action variable: N5a.
- ħ = h/(2π): N5b (named by its symbol).
- The wave of several turns on the tensor product: section 2.
- The spectral theorem for unitary matrices: N3b's proof (a theorem of linear algebra).
- The form A = nh of the old quantum condition ∮p dq = nh: N6 with A = 2πJ and s = ħ (the document does not say that A is ∮p dq).
- The photoelectric relation eV_stop = hν − W, slope h/e, and the oil-drop analysis (Stokes's drag on a sphere, buoyancy): behind N5d's quoted "Millikan's two routes test it"; not in Codex's list. The inventory on file labels the first IMPORT (O-158).
- Named by the document, and so not in this list: the SI's value of h (N5c); Millikan's two papers (N5d). Proved in the items, and so not in this list: the geometric sum and its bound (N3a), |μ| = 1 (N4a), the finite mean theorem (N3b), and N6 to N9.

*Written by Claude.*
