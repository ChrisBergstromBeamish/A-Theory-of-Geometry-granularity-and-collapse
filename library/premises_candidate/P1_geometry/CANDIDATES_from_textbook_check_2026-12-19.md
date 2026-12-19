# Candidates from the textbook check of the Geometry (premise P1; axioms A1 and A2)

19 December 2026. Written by Claude (the second checker). It draws on Codex's comparison (`codex_textbook_v0.6/REPLY_textbook.md`) and on the second check of it (`SECOND_CHECK_textbook_findings_2026-12-19.md`, this folder), both of `GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.6.md`.

**What this is.** A list of candidates for the author: the places where the document's mathematics parts from textbook physics, as the second check confirms them. **Nothing in it has gone into a mapping document** (`ideas.json`, `requirements.json` or any other). **It does not say which side is right.** A difference from textbook physics is not an error of the document, and agreement is not a result. For each place the list gives the textbook's premise the difference rests on, and the observation that could decide, with whether that observation is on file. The Geometry is a premise by the author's word (msg_2159), and nothing is offered in its place. General relativity is left out: Kaluza–Klein theory, the one textbook theory in which internal directions are coordinates of points, is a theory of general relativity in more dimensions and is not compared. Special relativity is not worked here.

**Codex found no DISAGREES and no contradiction, and the second check found none.** The entries below are places where one side has mathematics that the other does not have for spin, colour and electric charge, or where the same mathematics plays a different role.

**One point underlies entries 1 to 4.** The document does not fix which functions on G/H are waves of the world, nor their kind (N17d, NOT FIXED), nor a metric (N15c, NOT FIXED), nor an equation of change. The mathematics in each entry holds as stated. Whether an observation can decide between the two sides depends on that open point; each entry says so.

Textbook places are from memory; none was read at a source. "The document's two attributes named in S2" are the two attributes that follow inertia in the register's A2; their names are not written here.

---

## 1. An internal point space over every event, and 16 continuous arguments

- **The document's statement.** N2b, N3a, N7 (MODEL PREMISE, by the author's decision S3): the Geometry is E × G/H, with G = SU(2) × SU(3) × U(1) and H = ⟨h₁, h₂⟩ of nine elements. N16a: the wave is a map Φ : E × G/H → V, with V any set. N18a, N27a (MODEL PREMISE): the 16 arguments are 4 of the event and 12 internal directions, 3 for spin, 8 for colour and 1 for electric charge, and none for flavour, inertia or the two attributes named in S2. N5c: twelve real numbers name points of G/H continuously only on parts of it. **Left not stated:** which functions on G/H are waves (N17d); the topology of E (the chart premise, NOT STATED ON FILE).
- **The textbook's statement.** A particle's wave is ψ_{αai}(x): a function of the four coordinates of an event, with finite indices for spin (α, 2j + 1 values), colour (a, 3 values for a quark) and generation (i, 3 values). Its charge is the label n of the U(1) representation e^{inθ}, with n = 3Q/e (Wigner, Ann. Math. 40, 149 (1939); Greenberg, Phys. Rev. Lett. 13, 598 (1964); Han and Nambu, Phys. Rev. 139, B1006 (1965); Sakurai and Napolitano, 3rd ed., chapters 1 to 3). Spin, colour and charge have no internal coordinates. The only 16-dimensional textbook object here is the principal bundle of the 12-dimensional gauge group SU(3) × SU(2)_L × U(1)_Y over spacetime (Nakahara, 2nd ed., chapters 9 and 10). On it a particle's amplitude changes under the whole group, ψ(X, gk) = ρ(k)⁻¹ψ(X, g), so it is fixed by its values at one point of each fibre.
- **The exact difference.** The document has 12 continuous internal arguments for spin, colour and charge; the textbook has none. The document's Φ on E × G is unchanged only under the finite H. So, sector by sector, it holds every representation ρ of G, as often as dim V_ρ^H (Peter–Weyl). Examples: a spin-½ colour triplet with n = 5 (charge 5e/3), three times; a spin-½ colour sextet with n = 1, six times; functions of every winding n (N27b′(iii)). The textbook's list holds the observed representations only. On flavour and inertia the two sides agree: neither gives them coordinates.
- **The textbook's premise.** The internal attributes are labels of finite-dimensional representations, chosen to fit observed states. *Kind:* postulates of the textbook's particle description.
- **The observation that could decide.** Whether states exist in sectors that functions on G/H hold and the textbook's list does not, for example the spin-½ colour triplet of charge 5e/3. **Not on file.** The free-quark searches (O-006, LISTED ONLY) and Lee and others, Phys. Rev. D 66, 012002 (2002) (O-004, O-005, read from the primary: "no drops further than 0.15 e from the nearest integer") bear on free fractional charges, which is a different question. The observation decides only once the document states which functions on G/H are waves (N17d).
- **Statement or reading.** The point space and the 16 arguments are statements of the document (MODEL PREMISES). That every function on G/H is a wave is not stated.
- **Verdict.** CONFIRMED (Codex's N2b, N3a, N7, N16a, N18a and N27a blocks; its A2, A3, A11, A22, B15 and C3). The textbook's own wave form and its 16-dimensional bundle are additions of the second check.

## 2. The subgroup divided by: h₁, joining spin to colour

- **The document's statement.** N9a to N9i: H = ⟨h₁, h₂⟩, with h₁ = (diag(ζ, ζ⁻¹), ζI₃, 1) and h₂ = (I₂, ζI₃, ζ), ζ = e^{2πi/3}. H ≅ ℤ/3 × ℤ/3 has nine elements. It is not normal in G, and it is not a product of subgroups of the three factors. G/H is a smooth, compact, connected 12-manifold; it is not a group. N11c, N11d: of the eight returns h ≠ e, two need colour and the electric factor (h₂, h₂²), and six need spin (h₁, h₁²; h₁h₂², h₁²h₂; h₁h₂, h₁²h₂²). Consequences that no item states, confirmed by the check: the kernel of G's left action on G/H is ⟨h₂⟩, and π₁(G/H) ≅ ℤ/3 × ℤ (Codex B14, B16).
- **The textbook's statement.** The group of colour and charge that acts on all observed states is (SU(3) × U(1))/⟨(ζI₃, ζ)⟩ ≅ U(3). The Standard Model's group is (SU(3) × SU(2)_L × U(1)_Ŷ)/Γ with Γ ⊆ ⟨(ζI₃, −I₂, e^{iπ/3})⟩ ≅ ℤ/6 (D. Tong, JHEP 07 (2017) 104, §§2–3). Every such subgroup is central and is the kernel of the action on all observed states. The common kernel of the spin, colour and charge representations of the observed spin-½ particles is ⟨h₂⟩ (Codex B13, recomputed). The textbook divides SU(2) of spin by {±I₂} only for its action on space and on integer spin. π₁(U(3)) ≅ ℤ, and the textbook uses this group's closed loops for the allowed magnetic charges (Goddard, Nuyts and Olive, Nucl. Phys. B 125, 1 (1977)).
- **The exact difference.** h₁ ∈ H, while h₁ acts as diag(ζ, ζ⁻¹) ≠ I₂ on every spin-½ colour singlet (the neutron, with charge 0, as much as the electron) and as diag(ζ², 1) ⊗ I₃ ≠ I₆ on every spin-½ colour triplet. H is not central (it is not even normal); the textbook's Γ is central. The returns that need spin, and the factor ℤ/3 in π₁(G/H) ≅ ℤ/3 × ℤ against π₁(U(3)) ≅ ℤ, have no textbook counterpart. **What agrees (it decides nothing):** the group that acts. The kernel of the document's left action is ⟨h₂⟩, the textbook's common kernel, so G/⟨h₂⟩ ≅ SU(2) × U(3) acts on both sides. The difference lies in the point space and its stabilizer, not in the transformations.
- **The textbook's premise.** A transformation is identified with the identity exactly when it changes no observed state; there is no internal point space and so no stabilizer. *Kind:* a definition, with the kernel derived from the observed charges and colours.
- **The observation that could decide.** The kernel ⟨h₂⟩ rests on the charges of colour triplets (charge 2e/3 or −e/3, so n ≡ 2 mod 3) and of colour singlets (whole multiples of e). **On file, read from the primary:** Lee and others 2002 (O-004, O-005), and D0, Phys. Rev. D 90, 051101 (2014) and CDF, Phys. Rev. D 88, 032003 (2013) on the top charge (O-007 to O-010, THROUGH A MODEL). These do not decide: both sides give the same, since H contains h₂. For h₁ the document's mathematics gives a selection of the values of m in the right index of each sector, 2m + τ + r ≡ 0 (mod 3), and with it the number of copies (entries 3 and 4). An observation of the number of copies sector by sector could decide once the document fixes which sectors are waves. **Not on file** for h₁.
- **Statement or reading.** h₁, h₂ and H are the site's definition taken into the document (N9a, DEFINITION, under N2b, MODEL PREMISE). The rest is MATHEMATICS of the document.
- **Verdict.** CONFIRMED (Codex's A4 to A7, C1 and C2). The agreement on the acting group and the comparison of π₁ are additions of the second check.

## 3. Three copies, as many as the colour dimension

- **The document's statement.** N18b (MATHEMATICS): for ρ_n(S, U, u) = uⁿ·(S ⊗ U) on ℂ² ⊗ ℂ³ with n ≡ 2 (mod 3), W = {w : ρ_n(h)w = w for all h ∈ H} = e₂ ⊗ ℂ³, of dimension 3; for other n, W = 0. The functions g ↦ Σ_j w_j†ρ_n(g⁻¹)v_j form a space of dimension 18 (N27b′). Found by the check: W = e₂ ⊗ ℂ³ means that the copy index is the right colour index. In every sector with τ + n ≡ 0 (mod 3), where τ is the exponent of ζI₃ on the colour representation C, the number of copies is dim C times the number of values m (−j ≤ m ≤ j) with 2m + τ ≡ 0 (mod 3); in the other sectors it is 0 (recomputed in 4,095 cases). For a spin-½ colour triplet that is 3 × 1 = 3. **Left not stated:** that the copies are the flavours is the site's statement (9.1 line 328; 9.2 line 319), not mathematics (N18b). How many copies the Geometry has as a whole is NOT STATED ON FILE (N27e).
- **The textbook's statement.** Three generations, ℂ³_generation ⊗ ℂ²_spin ⊗ ℂ³_colour, 18 complex amplitudes per charge (Codex B32). The number of generations is an input, separate from the number of colours, which is another input.
- **The exact difference.** In the document's sector, the number of copies equals the dimension of the colour representation, by the mathematics: 3 for a triplet, 6 for a sextet. In the textbook, the number of generations (3) and the number of colours (3) are independent numbers. The 18 amplitudes agree.
- **The textbook's premise.** The number of generations and the number of colours are separate observed inputs. *Kind:* observations fitted by the textbook's model.
- **The observation that could decide.** The number of generations, N_ν = 2.9840 ± 0.0082 (LEP and SLD, Phys. Rept. 427, 257 (2006), eq. 7.8; **on file, read at source**, `READING_lep_zpole_2006.md`, THROUGH A MODEL). The number of colours, from the two-photon decay rate of π⁰ (its mean life (8.43 ± 0.13) × 10⁻¹⁷ s, O-080, **LISTED ONLY**; the textbook's step from it to the number of colours is not on file). Both are 3, so they do not decide. A sector whose colour representation has a dimension other than 3, with observed generations, would decide; none is observed.
- **Statement or reading.** The three copies and their tie to the colour index are mathematics of the document. Reading them as the flavours is the site's statement.
- **Verdict.** CONFIRMED (Codex's C5, A14, A21). The tie to the colour dimension is an addition of the second check.

## 4. One copy in the twisted scalar sector of S17(c), against three lepton generations

- **The document's statement.** N17e (MATHEMATICS): for ρ_n(S, U, u) = uⁿ·S on ℂ² (a spin-½ colour singlet), no ordinary scalar function g ↦ ξ†ρ_n(g⁻¹)η with ξ, η ≠ 0 is a function on G/H, for every n. With χ(h₁) = ζ⁻¹ and χ(h₂) = 1, as in S17(c), such a function is χ-twisted exactly when ξ ∈ ℂ·e₁ and 3 | n. Found by the check: the admissible ξ form one line, so the twisted scalar sector holds exactly one copy for each n with 3 | n (n = −3 and 0 included), each with the whole spin-½ left action (η ∈ ℂ²). Recomputed: one copy for n = −3, 0, 3; none for n = −2, −1, 1, 2. **Left not stated:** the kind of wave (N17d, NOT FIXED). The site's number three for the leptons comes from twisted one-forms (Article 4.3 line 239), which the document does not work out (N27e, NOT STATED ON FILE).
- **The textbook's statement.** Three lepton generations of each charge: the electron, muon and tau with charge −e, and three neutrinos with charge 0 (Codex N27e).
- **The exact difference.** 1 copy against 3, for each lepton charge, on the reading named below.
- **The textbook's premise.** Three generations of leptons. *Kind:* an observation, taken as an input.
- **The observation that could decide.** Three charged leptons with distinct rest energies. **On file, read at source:** `READING_lepton_rest_energies.md` (Belle II, Phys. Rev. D 108, 032006 (2023); BESIII, Phys. Rev. D 90, 012001 (2014)) and `READING_delco_1978.md` (DELCO, Phys. Rev. Lett. 41, 13 (1978)); also O-047 to O-049 (LISTED ONLY) and O-069 (NAMED ONLY). The textbook gives 3; the twisted scalar sector gives 1.
- **Statement or reading.** A reading only: the document does not state that the lepton wave is a twisted scalar of kind (c).
- **Verdict.** A difference found in the second check, exact on the reading named. It is not in Codex's list C: Codex's C4 says that the document "makes no assertion that all physical lepton states must be represented by the excluded ordinary scalar coefficients", which is right, and does not give the twisted sector's number of copies.

## 5. A metric on internal points: lengths per radian

- **The document's statement.** N13a (DEFINITION, the site's metric for a calculation): B(Y, Y) = R_S²Σs_j² + R_C²Σc_a² + R_E²φ², with R_S, R_C, R_E lengths per radian on the spin, colour and electric factors. N13b: with it G/H is a Riemannian manifold. N15a (MATHEMATICS): the metrics that left multiplication keeps form a family of 1 + 55 = 56 numbers. **Left not stated:** which metric is the Geometry's (N15c, NOT FIXED), and R_S, R_C, R_E (N15d, NOT FIXED: nothing on file fixes them from an anchor).
- **The textbook's statement.** The Ad(G)-invariant inner products on the Lie algebra of a compact gauge group are one positive multiple of the trace form for each simple factor and one positive number for each U(1). Their constants are the measured, dimensionless strengths: g_s, g, g′ for SU(3) × SU(2)_L × U(1)_Y (Weinberg 1996, vol. II, §15.2). This is the same three-parameter family as N13a (the Ad(G)-invariant forms on 𝔤 have dimension 3, recomputed), but for colour, weak isospin and hypercharge, not for spin and U(1)_Q. The spin group has no such constant. In another role, the textbook has N15a's structure: a rigid body with a three-fold axis has an inertia tensor that is a multiple of the identity across the axis and joins nothing across the axis to the axis (Landau and Lifshitz, Mechanics, 3rd ed., §32).
- **The exact difference.** Lengths per radian of internal points (document) against dimensionless strengths of transformations (textbook). The document gives the spin factor a length R_S, where the textbook gives the spin group no constant of this kind.
- **The textbook's premise.** The form of the inner product follows from invariance; its constants are observed strengths of interactions. No length is attached to an internal direction outside Kaluza–Klein theory, which is not compared.
- **The observation that could decide.** None that the items decide, since no R is fixed and no metric chosen. On file, NAMED ONLY (O-071, O-072): α_s(m_Z) = 0.1180 ± 0.0009; g_s = 1.0583, g = 0.63811 and g′ = √(3/5) × 0.467453 at 1 TeV, THROUGH A MODEL. These are strengths, not lengths; they bear on R_S, R_C, R_E only through a relation the document does not state. **Not on file** for the lengths.
- **Statement or reading.** N13a is a DEFINITION; N15a is MATHEMATICS; the choice is NOT FIXED.
- **Verdict.** CONFIRMED (Codex's N13a, N15a, A8, A9, C7). The textbook's family of strength constants and the rigid-body structure are additions of the second check.

## 6. Spin as an internal factor

- **The document's statement.** Section 0 and N2b: G = SU(2) × SU(3) × U(1), "in the site's order: spin, colour, electric". G acts on G/H by left multiplication (N9i). No item states an action of the spin factor on the events E, or any relation between it and rotations of x, y, z.
- **The textbook's statement.** The spin group SU(2) is the rotation part of SL(2, ℂ), the double cover of the Lorentz group. It acts on the events (through SO(3) = SU(2)/{±I₂}) and on the spin amplitudes ℂ^{2j+1} together (Wigner 1939; Weinberg 1995, vol. I, §2.5; Codex B4, B5). Under the hypotheses of relativistic scattering, the Lie algebra of symmetries is the Poincaré algebra plus an internal algebra that commutes with it (Coleman and Mandula, Phys. Rev. 159, 1251 (1967)).
- **The exact difference.** In the textbook the spin group acts on events and carries no internal coordinate. In the document it is a factor of the internal group, with 3 internal directions, and nothing is stated about the events. The document's 𝔤 = su(2) ⊕ su(3) ⊕ iℝ is a direct sum, so its spin part commutes with colour and charge at the level of the Lie algebra. Its joining by h₁ is a finite identification, which Coleman and Mandula's statement about Lie algebras does not address. The document has no scattering theory, so nothing is compared there.
- **The textbook's premise.** Spin is the representation of the rotation part of the relativistic symmetry group. *Kind:* a postulate of special relativity with quantum theory; special relativity is not worked here.
- **The observation that could decide.** None that the items decide. **Not on file.**
- **Statement or reading.** The spin factor of G is the site's naming (section 0). The absence of a relation to E is something the document does not state, so this is not a contradiction.
- **Verdict.** CONFIRMED in Codex's B4, B5 and 2.5; the comparison with Coleman and Mandula is an addition of the second check.

---

## Mathematics of the document with no textbook counterpart for spin, colour and charge (Codex's list A, as checked)

- The Geometry E × G/H as a point space over every event, with 16 continuous arguments (N2b, N3a, N7, N16a, N18a, N27a).
- h₁, the stabilizer H of nine elements that is not normal, the six returns that need spin, and π₁(G/H) ≅ ℤ/3 × ℤ (N9a to N9i, N11c, N11d).
- Not formed factor by factor, yet a product as a bare manifold (N9h). For ⟨h₂⟩ alone the same three statements are the textbook's: U(3) is not formed factor by factor and is SU(3) × U(1) as a manifold. For H, with h₁, they have no counterpart.
- Lengths per radian on internal points, the orthogonal product metric and the 56-parameter family (N13a, N13b, N15a), and the numerical metric of N15b.
- Waves on G/H that are invariant or twisted, the chosen character, the missing scalar sector of spin-½ colour singlets, the sectors with no copies, three copies from H (N17a to N17e, N18b, N27b, N27b′).
- The spin directions off the diagonal that depend on the representative (N26b).
- The path domain in E × G/H with no condition on the direction of t (N24a, N24b).
- In another role, textbook physics has much of this mathematics: the orientation space SO(3)/Γ of a rigid body with point group Γ, its rotational waves (invariant or changed by a character), the number of times each level occurs, and its inertia tensor (Landau and Lifshitz; Wilson, J. Chem. Phys. 3, 276 (1935)). On file and read at source: Dennison 1927, whose rotational states of the hydrogen molecule fall into two groups that do not combine, in the proportion 1 to 3 (`READING_dennison_1927.md`, THROUGH A MODEL). Codex's list A speaks of the particular objects; it remains correct.

## Textbook statements the document uses without naming them as the textbook's (Codex's list D, as checked)

- E = ℝ × ℝ³ and s = ct: S1, S4, N1a, N4a. The symbol M^{3,1} names the textbook's flat space of signature (3,1); the document takes from it only the number of directions and says so (S1, DIFFERENCE).
- c = C: S4 and N4c (9.2 line 412). The document leaves C's value unused and unchecked; the value 299 792 458 m/s is the textbook's.
- SU(2) for spin, SU(3) for colour and U(1) for electric charge: section 0, from S7 and S9.
- The normalization 2·tr(T_iT_j) = δ_ij with the Pauli and Gell-Mann matrices: S13, S14, N13a.
- uⁿS for a spin-½ colour singlet with n = −3 or 0 (the lepton charges): S17(c), N17e.
- uⁿ(S ⊗ U) for a spin-½ colour triplet, and n = 3Q/e: S18 and S19 through N18b (Article 4.1 line 248); section 0; S2, DIFFERENCE (5).
- M = U_u†U_d as the overlap of two orthonormal mass bases: S27, N27c (9.2 line 402).
- Named and not used, so not in this list: m = E_rest/C² (N18c, N27f).

## Agreements (they decide nothing)

- The group that acts: G/⟨h₂⟩ ≅ SU(2) × U(3) on both sides (entry 2).
- −I₂ in the spin factor is not identified with e on either side.
- Colour-triplet sectors need n ≡ 2 (mod 3), and colour-singlet sectors 3 | n, on both sides.
- In the sector of N18b, 18 complex amplitudes per charge on both sides.
- No coordinates for flavour and inertia on either side.

*Written by Claude.*
