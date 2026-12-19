# Second check of Codex's textbook findings on the Geometry (premise P1; axioms A1 and A2)

19 December 2026. Written by Claude (a second, independent checker; not the lead).

**What was checked.** Codex's comparison of `GEOMETRY_MATH_UNDER_EACH_SENTENCE_v0.6.md` with textbook physics (`codex_textbook_v0.6/REPLY_textbook.md`, 5,407 lines; what Codex was asked: `codex_textbook_v0.6/MESSAGE_textbook.md`, its note and task). Codex's totals: 75 items; AGREES 19, AGREES IN A SPECIAL CASE 35, DISAGREES 0, SILENT 11, THE DOCUMENT STATES NOTHING 10, NOT COMPARED IN THIS RUN 0. Its list A has 22 entries, list B 37, list C 8 (C1 to C8, each written as a place where no contradiction holds), list D five parts (D1, a table of 12 rows; D2 to D5).

**What was checked of it.** As the brief and its addendum ask: all 35 AGREES IN A SPECIAL CASE; every entry of lists A, B, C and D; every AGREES on an item labelled MODEL PREMISE (there is one, N1a); and a sample of the AGREES, every third in the reply's order starting with the first (N1a, N4b, N9a′, N12, N17a, N22, N27c). Each AGREES is short, so the other twelve were checked as well. The SILENT and THE DOCUMENT STATES NOTHING verdicts were not checked one by one; where a finding below bears on one of them (N9a, N9h), it says so.

**How.** The document was read whole, then the reply whole, then the message's note and task. Before Codex's blocks were compared, the mathematics of sections 4 to 7 of the document was worked again in exact arithmetic (section 2 below). The scripts are kept in `check_scripts_textbook_2026-12-19/`: `cyc12.py` (exact arithmetic in ℚ(ω), ω = e^{2πi/12}, the rational numbers with the twelfth roots of unity adjoined, which hold ζ, i and e^{iπ/3}), `check_group_H.py` (H, G/H, the returns, the kernel of the left action, the textbook's common kernel and its element of order 6, the construction of N9h(c)) and `check_metric_reps_numbers.py` (multiplicities in every sector tested, the invariant metrics, the numbers of N15b, Casimir values, N13a′, N21c, N22, N27b′, N27c). Every result they gave is written below. One test of my own first printed "False": it compared the turn of N15a with 4π/3 in the order (s₁, s₂), where the turn is 2π/3; in the document's coordinate w = (s₂ + i·s₁)/2 it is 4π/3. The test now checks both orientations, and both hold.

**What this is not.** It does not say which side is right. Agreement with a textbook is not a result here, and a difference is not an error. Nothing in the document is weakened, changed or filled in, and no wording is proposed. The Geometry is a premise by the author's word (msg_2159): no textbook structure is offered in its place. General relativity is left out: where a textbook statement on a subject belongs to it (Kaluza–Klein theory, below), it is named and not compared. Special relativity is not the subject: for N1a, N1b, N4a, N4c and for Codex's B1 to B6, B28 to B31, B35 and C6, the textbook's statement and its kind are checked as statements, and no derivation in that theory is written. No web was used: every textbook place below is from memory unless it says otherwise. Observations were searched in `theory_repo/library/fixing/OBSERVATIONS_ON_FILE_v0.1.md`, `theory_repo/library/fixing/readings/READ_AT_SOURCE.json` and the document's own items (none of its items is OBSERVED).

**Verdicts.** CONFIRMED, WRONG (with what is right), PARTLY (with which part), NOT CHECKED (with why).

**Words.** The document's sentences S2 and S18 hold two phrases the author has refused. They are not copied and S2 and S18 are not quoted; "the two attributes named in S2" stands for the two attributes that follow inertia there. Codex's LaTeX command for upright names is not copied; names are written in plain text. Books whose titles hold a word this work does not use are cited by author, year and chapter only. The textbook's theory of quarks and gluons is called quantum chromodynamics; its strength constants for the colour, weak-isospin and hypercharge interactions are written g_s, g and g′.

---

## 1. Summary

**Tally: 137 findings of Codex's checked. CONFIRMED 135, PARTLY 2, WRONG 0, NOT CHECKED 0.** By part: the 35 AGREES IN A SPECIAL CASE, all CONFIRMED; the 19 AGREES, 17 CONFIRMED and 2 PARTLY (N4c, N17a); list A, 22 entries, all CONFIRMED; list B, 37 entries, all CONFIRMED; list C, 8 entries, all CONFIRMED, and its opening sentence ("No direct contradiction is established by the supplied N items") is confirmed: this check found no contradiction either; list D, 16 findings (the 12 rows of D1, and D2, D3, D4, D5), all CONFIRMED. Every formula and every small instance Codex gives came out right when recomputed. The textbook places it names are from memory; none was read at a source.

**What this check found.** No DISAGREES and no contradiction was found. The places where the document's mathematics parts from textbook physics are places where the document has mathematics the textbook does not have for spin, colour and electric charge, or the textbook has mathematics the document does not have. Six differences stand (section 10; the candidates file gives each in full):

1. An internal point space over every event, and a wave with 16 continuous arguments, against the textbook's wave with 4 continuous arguments and finite indices for spin, colour and generation (N2b, N3a, N7, N16a, N18a, N27a).
2. The group H divides G by a subgroup of nine elements that is not normal and joins spin to colour (h₁), against the textbook's identifications by central subgroups only. The group that acts is the same on both sides: the kernel of the document's left action is ⟨h₂⟩, the textbook's common kernel, so G/⟨h₂⟩ ≅ SU(2) × U(3) acts on both. The difference lies in the point space: its stabilizer, its returns that need spin, and its fundamental group ℤ/3 × ℤ against ℤ (N9a to N9i, N11c, N11d).
3. Three copies, whose number in the document's sector is the dimension of the colour representation (the copy index is the right colour index), against three generations taken by the textbook as an input independent of the number of colours (N18b, N27b). That the copies are the flavours is the site's statement, not the document's mathematics.
4. In the twisted scalar sector of S17(c), one copy for each charge with 3 | n, against three lepton generations. This holds only on a reading the document does not make (N17e; N17d NOT FIXED; N27e).
5. A Riemannian metric on internal points, with lengths per radian on the spin, colour and electric factors, against the textbook's dimensionless strength constants, which are the same three-parameter family of invariant forms (N13a), but for colour, weak isospin and hypercharge (N13a, N15a; N15c and N15d NOT FIXED).
6. Spin as a factor of the internal group with no action on the events stated, against the textbook's spin group, which acts on the events too and carries no internal coordinate (N2b, section 0; the document states nothing on the relation, so this is a difference in what each side has, not a contradiction).

| # | Finding | Verdict | One line |
|---|---|---|---|
| S-1 to S-35 | the 35 AGREES IN A SPECIAL CASE | 35 CONFIRMED | 26 are instances of a textbook theorem for the document's own G and H. 9 have a textbook case inside a wider document (N3b: the chart premise; N11c, N11d, N16c′, N23b: the case a = 0; N16a, N18a, N24a, N27a: a shared part). Additions in section 4. |
| AG-1 | N1a (MODEL PREMISE; sample) | CONFIRMED | The set and its four coordinates; the dictionary needs a choice of origin and frame (Codex says so). |
| AG-5 | N4c | PARTLY | The role of c agrees. The value 299 792 458 m/s is the textbook's; the document names C and leaves its value unused and unchecked. |
| AG-13 | N17a (sample) | PARTLY | The twisted condition agrees. The textbook's equivariant functions are continuous or smooth; N17a asks for neither (the document says so, S17 DIFFERENCE (4)). |
| AG, other 16 | N1b, N4a, N4b, N6a, N9a′, N9b, N9c, N12, N13a′, N16b, N17c, N21a, N22, N23a′, N24a′, N27c | 16 CONFIRMED | N27c: the mathematics is the overlap of two orthonormal bases of one space; the textbook's matrix sits in a weak transition, which the document does not have (Codex says so, C8). |
| A | list A, 22 entries | 22 CONFIRMED | Additions: textbook physics has much of the same mathematics in another role (the orientation space of a rigid body; U(3) for the ⟨h₂⟩ part of A6). |
| B | list B, 37 entries | 37 CONFIRMED | Nine textbook statements added (section 7). |
| C1 to C8 | list C | 8 CONFIRMED | Additions to C1, C2, C4, C5 and C7 (section 8). |
| D | list D, 16 findings | 16 CONFIRMED | The document's sentence for each row of D1 is given (section 9). |

---

## 2. The mathematics worked first

Each result below was reached by the scripts before Codex's block on it was compared, unless it says otherwise.

- **ζ and the generators.** ζ³ = 1, ζ ≠ 1, ζ⁻² = ζ, 1 + ζ + ζ² = 0. h₁ = (diag(ζ, ζ⁻¹), ζI₃, 1) and h₂ = (I₂, ζI₃, ζ) lie in G (unitary; determinant 1 in the first two factors). h₁h₂ = h₂h₁, h₁³ = h₂³ = e. (N9b, N9c)
- **H.** h₁^a h₂^b = (diag(ζ^a, ζ^{−a}), ζ^{a+b}·I₃, ζ^b) for all a, b from −4 to 4. The nine elements with a, b ∈ {0, 1, 2} are distinct and closed under products. (N9c, N9d)
- **H is not a product.** The projections of H onto the three factors have 3, 3 and 3 elements. A product of subgroups of the factors that equals H would be the product of these projections, which has 27 elements, while H has 9. This is a second proof of N9h; and (diag(ζ, ζ⁻¹), I₃, 1) ∉ H, as N9h's own proof finds.
- **H is not normal; the kernel of the left action.** (iσ₂)·diag(ζ, ζ⁻¹)·(iσ₂)⁻¹ = diag(ζ⁻¹, ζ), and (diag(ζ⁻¹, ζ), ζI₃, 1) ∉ H (N9i). Under conjugation by three test elements of G (one with spin part iσ₂, one with iσ₁, one with spin part [[(1+i)/2, −(1−i)/2], [(1+i)/2, (1−i)/2]], colour part a cyclic permutation matrix and electric part (3 + 4i)/5), only h₂⁰, h₂ and h₂² stay in H, and these three commute with every test element. With Codex's argument (B14: a finite normal subgroup of a connected group is central, and h₁^a h₂^b is central only if a ≡ 0 mod 3), the kernel of the left action of G on G/H is ⟨h₂⟩. So the group that acts on G/H is G/⟨h₂⟩. With φ(U, u) = u⁻¹U, (SU(3) × U(1))/⟨(ζI₃, ζ)⟩ ≅ U(3) (the three elements (ζ^b·I₃, ζ^b) go to I₃; φ is onto U(3), since for V ∈ U(3) a u with u⁻³ = det V gives U = uV ∈ SU(3)). So G/⟨h₂⟩ ≅ SU(2) × U(3) as groups.
- **Returns (N11c, N11d).** Of the eight returns h ≠ e: h₂, h₂² need colour and the electric factor; h₁, h₁² need spin and colour; h₁h₂², h₁²h₂ need spin and the electric factor; h₁h₂, h₁²h₂² need all three. The path of N11c ends at h, since ζ^{−2r} = ζ^r for r = 0, 1, 2.
- **Fundamental group (Codex B16).** (diag(ζ^a, ζ^{−a}), ζ^{a+B}·I₃, e^{2πiB/3}) = h₁^a h₂^{B mod 3} for a = 0, 1, 2 and B from −7 to 7. So the preimage of H in SU(2) × SU(3) × ℝ is {(a, B) : a ∈ ℤ/3, B ∈ ℤ} with addition, and π₁(G/H) ≅ ℤ/3 × ℤ. The part with a = 0 is π₁(G/⟨h₂⟩) = π₁(SU(2) × U(3)) ≅ ℤ.
- **N9h(c).** diag(ζ, ζ⁻¹, 1)·diag(1, ζ⁻¹, ζ) = ζ·I₃. For three test values of S, Λ(SΔ) = ζ·Λ(S) and Λ(S) ∈ SU(3); Θ(ζu) = ζ⁻¹Θ(u) with det Θ(u) = 1. The middle entry U·Λ(S)⁻¹·Θ(u) and u³ are the same at all nine representatives, for nine test pairs (S, U). Every choice of representative and cube root in the inverse gives the same point of G/H.
- **The adjoint action (N15a, N26b).** In the basis iσ_j/2, iλ_a/2, i of 𝔤, Ad(h₁) is the identity on the ten directions of colour, the electric factor and the diagonal spin direction. On the plane P of the two spin directions off the diagonal it is [[−1/2, −√3/2], [√3/2, −1/2]]: a turn by 2π/3 in the order (s₁, s₂), and by 4π/3 in the document's w = (s₂ + i·s₁)/2 (w ↦ ζ²w). Ad(h₁^a h₂^b) keeps x and multiplies w by ζ^{2a}, which is 1, ζ², ζ for a = 0, 1, 2.
- **Invariant metrics.** The symmetric bilinear forms on 𝔤 that Ad(H) keeps form a space of dimension 56 = 1 + 55 (N15a). Those that Ad(G) keeps form a space of dimension 3: one multiple of the trace form on su(2), one on su(3), one number on iℝ. That is exactly the family of N13a. For Y_S in P, −2R_S²·tr(Y_S²) = 4R_S²·|w|² (N15a(iii)). For comparison, for so(3) and a turn by 2π/3 about one axis, the invariant symmetric forms have dimension 2.
- **Multiplicities (N17e, N18b; Codex B18).** For ρ = D^{(j)} ⊗ C ⊗ (u ↦ uⁿ), with τ the exponent of ζI₃ on C, the dimension of {w : ρ(h)w = conj(χ(h))·w for all h ∈ H}, with χ(h₁) = ζ^r and χ(h₂) = ζ^s, was computed as the average of χ(h)·tr ρ(h) over H. It equals Codex's formula, dim C × 1[τ + n + s ≡ 0] × (the number of m from −j to j with 2m + τ + r ≡ 0 mod 3), in all 5 × 7 × 13 × 9 = 4,095 cases tested (2j from 0 to 4; C trivial, 3, 3̄, 8, 6, 6̄, 10; n from −6 to 6; all nine χ). Spin ½ and a colour triplet, χ = 1: 3 copies for n = −1 and n = 2, and none for n = −3, −2, 0, 1, 3. Spin ½ and a colour singlet: χ = 1, none for every n; χ(h₁) = ζ⁻¹, χ(h₂) = 1: one copy for n = −3, 0, 3 and none for n = −2, −1, 1, 2. Further sectors: a colour sextet of spin ½ with n = 1 has 6 copies; a colour octet of spin 1 with n = 0 has 8; a colour octet of spin ½ with n = 0 has none; an antitriplet of spin ½ with n = −2 has 3.
- **N15b.** p² = 256035, q² = 19627449603, p² + q² = 19627705638, p²q² = 5025314059104105 (not a perfect square; its integer square root is 70889449), 49(p² + q²) = 961757576262. With integers only: 2116·p²q² < (49(p² + q²) − 36·26624907266)² = 3260914686², and 3260914650² < 2116·p²q². So 26624907266 < YᵀY < 26624907267, as the document says; to 40 digits, YᵀY = 26624907266.17167214798163654719647593689. The identity 2·tr(D²) + m²/4 = (49(p² + q²) − 46pq)/36 holds as a polynomial identity, and tr D = 0. (αI₁₂ + YYᵀ)·(1/α)·(I₁₂ − YYᵀ/(α + YᵀY)) = I₁₂ for α = 12/73 and a rational Y in twelve dimensions.
- **The rest.** 2·tr(T_jT_k) = δ_jk for T_j = σ_j/2 and 2·tr(T′_aT′_b) = δ_ab for T′_a = λ_a/2. Σ(σ_j/2)² = (3/4)·I₂ and Σ(λ_a/2)² = (4/3)·I₃ (Codex B21). 2T² = 1 exactly for T = ±1/√2, and the eigenvalue n²/(2R_E²) (N13a′). The eigenvalues of λ_a/2 (a ≤ 7) are −1/2, 0, 1/2, and the exponents of exp(t·iλ₈/2) at t = 4√3·π are 2π and −4π (N21c). (iσ₁)(iσ₂) = −iσ₃, (iσ₂)(iσ₁) = iσ₃ and det(iσ₁) = det(iσ₂) = 1 (N22). For N27b′, the exponents are 0 mod 3 in every tested case, cos³(π/3) = 1/8 ≠ 1/2, and cos³ t = (3 cos t + cos 3t)/4. For N27c, with M a unitary 3 × 3 matrix with entries in ℚ(i), conj(M)·Mᵀ = I₃, and the same wave is obtained in the two bases. The SU(3) centre exponent p + 2q ≡ p − q (mod 3), and dim C(p, q) = (p+1)(q+1)(p+q+2)/2 gives 1, 3, 8, 6, 10 (Codex B9).

---

## 3. The textbook's objects beside the document's: groups, subgroups divided by, numbers of dimensions

The brief asks for this beside each place where textbook physics uses a group, a subgroup it divides by, or a number of dimensions for spin, colour or electric charge. Places are from memory.

| Subject | The document's object | The textbook's object, with its place | The difference as mathematics |
|---|---|---|---|
| Spin: the group | SU(2), the first factor of G = SU(2) × SU(3) × U(1). It acts on G/H by left multiplication. No item states an action of it on the events E. | SU(2), the double cover of the rotation group SO(3) = SU(2)/{±I₂}. It acts on the spin amplitudes ℂ^{2j+1} by D^{(j)}, and through SO(3) on the directions of space. It sits inside SL(2, ℂ), the double cover of the Lorentz group, kernel {±I₂} (Pauli, Z. Phys. 43, 601 (1927); Wigner, Ann. Math. 40, 149 (1939); Sakurai and Napolitano, 3rd ed., chapter 3; Weinberg 1995, vol. I, §2.5). | Same group, same real dimension 3. In the textbook it acts on the events and on amplitudes. In the document it acts on internal points, and nothing is stated about the events. |
| Spin: the subgroup divided by | No element of H other than e lies in the spin factor alone (N11d), and −I₂ ∉ H. | {±I₂} for the action on space and on integer spin. Nothing for half-whole spin, on which −I₂ acts as −1 (observed with neutrons: Rauch and others, Phys. Lett. A 54, 425 (1975); Werner and others, Phys. Rev. Lett. 35, 1053 (1975); not on file). | Agreement: (−I₂, I₃, 1) is not in the kernel of the document's left action and not in the textbook's common kernel (script). |
| Colour: the group | SU(3), the second factor, with 8 internal directions. | SU(3) of colour, acting on triplets ℂ³ (quarks), on 3̄ and on the octet, of complex dimension 8 when complexified (eight gluons) (Greenberg, Phys. Rev. Lett. 13, 598 (1964); Han and Nambu, Phys. Rev. 139, B1006 (1965); Fritzsch, Gell-Mann and Leutwyler, Phys. Lett. B 47, 365 (1973)). | Same group, same real dimension 8. The textbook's colour state of a quark is a vector of ℂ³; the document's internal point has 8 real colour directions. |
| Electric charge: the group | U(1), the third factor, with angle θ and winding n = 3Q/e (the site). | U(1) acting by e^{inθ}, with n = 3Q/e a whole number for every observed state (quarks 2 and −1, leptons −3 and 0). | Same group, same real dimension 1, same whole numbers n. |
| The subgroup the product is divided by | H = ⟨h₁, h₂⟩ ≅ ℤ/3 × ℤ/3, nine elements, not normal (N9d, N9i). G/H is a space of points, not a group. | Central subgroups only, each the kernel of the action on every observed state. For colour and charge: ⟨(ζI₃, ζ)⟩ ≅ ℤ/3, and (SU(3) × U(1))/ℤ/3 ≅ U(3). For SU(3) × SU(2)_L × U(1)_Ŷ: Γ ⊆ ⟨(ζI₃, −I₂, e^{iπ/3})⟩ ≅ ℤ/6 (D. Tong, JHEP 07 (2017) 104, §§2–3). For spin with colour and charge, the common kernel of the representations is ⟨h₂⟩ (Codex B13, recomputed). | h₂ is the textbook's element with I₂ in the spin place. h₁ = (diag(ζ, ζ⁻¹), ζI₃, 1) has no textbook counterpart: it acts as diag(ζ, ζ⁻¹) ≠ I₂ on every spin-½ colour singlet (on the neutron, charge 0, as much as on the electron) and as diag(ζ², 1) ⊗ I₃ ≠ I₆ on every spin-½ colour triplet. H is not central; Γ is. The kernel of the document's left action is ⟨h₂⟩, equal to the textbook's common kernel. |
| The number 12 | dim G/H = 1 + 3 + 8 = 12 internal directions of points (N5a, N26a). | The same three numbers as dimensions of the transformation groups. 12 = 8 + 3 + 1 is also the dimension of SU(3) × SU(2)_L × U(1)_Y, the twelve gauge bosons, whose SU(2) acts on weak doublets and whose U(1) is hypercharge, Q = T₃ + Y (Codex 2.5, B10, B11). | Same numbers. In the textbook they are dimensions of groups (and of the gauge group, with weak isospin and hypercharge in place of spin and U(1)_Q); in the document they are dimensions of a space of points. |
| Internal amplitudes | In the sector of N18b, ℂ⁶ = ℂ² ⊗ ℂ³ coefficients, three copies, 18 complex numbers per charge. | ℂ^{2j+1} ⊗ C, with C = ℂ³ for a quark, and three generations: ℂ³ ⊗ ℂ² ⊗ ℂ³, 18 complex numbers (Codex B32). | The same 18 in that sector. The textbook's 3 of generations is an input; the document's 3 is dim W = the dimension of the colour triplet (section 4, S-23). |
| The number 16 | E × G/H, 4 + 12 continuous arguments of the wave (N3b, N5b). | 4 continuous arguments and finite indices: ψ_{αai}(x). The only textbook object of dimension 16 here is the principal bundle of the 12-dimensional gauge group over spacetime (Codex B15; Nakahara, 2nd ed., chapters 9 and 10). A particle's amplitude is a function on it that changes under the whole group by ρ: ψ(X, gk) = ρ(k)⁻¹ψ(X, g). | The document's Φ on E × G is unchanged under the finite H only, so it holds every sector of functions on G/H (Peter–Weyl, Codex B19). The textbook's amplitude is fixed by its values at one point of each fibre, so it has 4 genuine continuous arguments. |
| Internal coordinates for spin, colour and charge | 3, 8 and 1 (N18a, N26a, N27a, MODEL PREMISE). | None: spin, colour and charge are labels of representations (Codex N18a, N27a, B15). The textbook statement in which internal directions are coordinates of points is Kaluza–Klein theory (Kaluza 1921; Klein, Z. Phys. 37, 895 (1926); Witten, Nucl. Phys. B 186, 412 (1981)). It is a theory of general relativity in more dimensions: **not compared**. | 12 against 0. |

---

## 4. The 35 AGREES IN A SPECIAL CASE

For each one: Codex's case, stated exactly; what the document's mathematics holds outside that case; the verdict. "Instance" means that the document states, for its own G and H, a case of a general theorem that Codex cites. Outside the case the document then states nothing: its mathematics is narrower as mathematics, and the only difference lies in the objects G and H, which are treated in section 3 and in list A.

- **S-1. N3b** (reply lines 503–556). *Case:* the chart premise, which is the item's own hypothesis: with it, dim(E × G/H) = 16. *Outside the case the document holds:* without the chart premise E has no dimension of its own. For every d ≥ 1 a bijection onto ℝ^d makes E a d-manifold, and the four coordinates are then not a chart (for d ≠ 4 always; for d = 4 with b = σ∘κ). Checked: every point of the ball U lies at distance more than |p − q| − r > r from q. Textbook physics gives the events the structure of ℝ⁴ with its usual topology (Codex N1c), which is the case. The document leaves the chart premise NOT STATED ON FILE. **CONFIRMED.**
- **S-2. N5a** (651–686). *Case:* H finite, dim H = 0, in dim(G/H) = dim G − dim H. Instance. **CONFIRMED.** The numbers 1, 3, 8 are the textbook's group dimensions (section 3).
- **S-3. N5b** (688–716). *Case:* B = G/H of dimension 12, with the chart premise: 16 and 13. Instance. **CONFIRMED.**
- **S-4. N5c** (718–748). *Case:* M = G/H, d = 12. Instance. **CONFIRMED.**
- **S-5. N9d** (946–979). *Case:* h₁, h₂ commute, have order 3 and ⟨h₁⟩ ∩ ⟨h₂⟩ = {e} (the spin entry fixes a mod 3, then the electric entry fixes b). Instance; recomputed. **CONFIRMED.**
- **S-6. N9e** (981–1011). *Case:* the free right action of the document's H, nine points in each fibre. Instance. **CONFIRMED.**
- **S-7. N9f** (1013–1049). *Case:* a free action of a finite group of nine elements (Lee, chapter 21). Instance. **CONFIRMED.**
- **S-8. N9g** (1051–1077). *Case:* G = SU(2) × SU(3) × U(1). Instance. **CONFIRMED.**
- **S-9. N9i** (1120–1159). *Case:* the document's H in the normality criterion; the conjugation was recomputed. Instance. **CONFIRMED.** *Addition:* a quotient of a compact group by a finite subgroup that is not normal, used as the space a wave depends on, is in textbook physics. It is the orientation space SO(3)/Γ of a rigid body whose point group Γ permutes identical nuclei (Landau and Lifshitz, Quantum Mechanics, 3rd ed., §§103 and 105; E. B. Wilson, J. Chem. Phys. 3, 276 (1935); from memory). There SO(3) is simple, so Γ is not normal. The left action is rotation in space; the right action is by the body's own symmetries.
- **S-10. N11a** (1163–1192). *Case:* the covering G → G/H, with deck transformations R_h. Instance. The deck group is exactly {R_h : h ∈ H}: G is connected and the fibre discrete, so a deck map g ↦ g·h(g) has h constant. So the covering is regular, as Codex uses. **CONFIRMED.**
- **S-11. N11b** (1194–1227). *Case:* H commutative, so h′⁻¹hh′ = h. Instance. **CONFIRMED.**
- **S-12. N11c** (1229–1275). *Case:* a = 0, the returns h₂ and h₂², which the textbook's identification of colour and charge has (without a spin entry). *Outside the case the document holds:* for a ≢ 0 (mod 3), six of the eight returns ≠ e, every lift must move in spin: h₁, h₁² with colour, h₁h₂², h₁²h₂ with the electric factor, h₁h₂, h₁²h₂² with both (recomputed). The textbook has no identification with a spin entry. The document's mathematics is wider. **CONFIRMED.** Candidate 2.
- **S-13. N11d** (1277–1313). As S-12; the table of eight returns was recomputed. **CONFIRMED.**
- **S-14. N11e** (1315–1359). *Case:* H commutative of exponent 3. Instance. Codex's remark, that three runs of a closed path have return e but need not be contractible, agrees with B16. **CONFIRMED.**
- **S-15. N13a** (1398–1442). *Case:* Codex gives a dictionary (a = R_S², b = R_C², d = R_E²), not a restriction. The document's B is the textbook's general Ad(G)-invariant inner product on 𝔤: the Ad(G)-invariant forms have dimension 3 (script). What is particular is the role. In the textbook the same family sets the strength constants of a product gauge group, one per simple factor and one per U(1) (Weinberg 1996, vol. II, §15.2; for SU(3) × SU(2)_L × U(1)_Y these are g_s, g, g′). They are dimensionless. The document's three numbers are lengths per radian of internal points, on spin, colour and the electric factor. **CONFIRMED.** Candidate 4.
- **S-16. N13b** (1504–1550). *Case:* B Ad-invariant; distances are the least of nine. Instance. **CONFIRMED.**
- **S-17. N15a** (1552–1601). *Case:* H's adjoint action, a turn of P and the identity on Q, 2 + 10 directions, 1 + 55 = 56; recomputed. Codex's "rotation through 2π/3" holds in the order (s₁, s₂), and the document's 4π/3 holds in w; both orientations generate the same group of three turns (section 2). Instance (Kobayashi and Nomizu, vol. II, chapter X). **CONFIRMED.** *Addition:* textbook physics has the same structure for a rigid body with an axis of three-fold symmetry. Its inertia tensor is a positive multiple of the identity across the axis and joins nothing across the axis to the axis (Landau and Lifshitz, Mechanics, 3rd ed., §32: the body is a symmetric top). The invariant forms then have 2 parameters (script).
- **S-18. N16a** (1714–1752). *Case:* the textbook's wave ψ : ℝ × K → ℂ or ℂ^r on a configuration space K, with K = ℝ³ × G/H. The textbook has a configuration space that holds a quotient of a compact group by a finite subgroup for a rigid body: K = ℝ³ × SO(3)/Γ. For spin, colour and charge its wave is ψ_{αa}(t, x), with finite indices (Codex B15, B22). *Outside the case the document holds:* V any set, no regularity, no normalization (N16a), and an internal point as an argument for spin, colour and charge. **CONFIRMED.** Candidate 1.
- **S-19. N16c′** (1823–1861). *Case:* the document's H, nine representatives, labels as many as the whole numbers; the textbook's colour–electric part is the subset a = 0. *Outside the case the document holds:* the labels with a = 1, 2, which change S to SΔ^a. **CONFIRMED.**
- **S-20. N17b** (1897–1942). *Case:* (r, s) = (2, 0), since ζ² = ζ⁻¹. Instance. **CONFIRMED.**
- **S-21. N17e** (2026–2094). *Case:* the document's h₁, with ρ_n(h₁) = Δ, in the textbook's fixed-vector test. Instance; recomputed for n from −3 to 3. **CONFIRMED.** *Addition:* the twisted scalar sector of S17(c) holds exactly one copy for each n with 3 | n. The admissible ξ form the line ℂe₁, and each copy carries the whole spin-½ left action, η ∈ ℂ². Candidate 6 (a reading).
- **S-22. N18a** (MODEL PREMISE; 2098–2136). *Case:* the shared statement that flavour, inertia and the electric response have no continuous coordinates (the response that belongs to general relativity is not compared). *Outside the case the document holds:* 12 continuous internal directions for spin (3), colour (8) and charge (1). The textbook gives these three none either: its wave is ψ_{αai}(x) (Codex's own block). So the agreement is on flavour and inertia. On spin, colour and charge the two differ, 12 continuous internal arguments against none. **CONFIRMED.** Candidate 1.
- **S-23. N18b** (2138–2244). *Case:* V = ℂ² ⊗ ℂ³ with ρ_n, in the textbook's multiplicity theorem m_ρ = dim V_ρ^H. Instance; recomputed: dim W = 3 for n ≡ 2 (mod 3), 0 otherwise. **CONFIRMED.** *Addition:* W = e₂ ⊗ ℂ³, so the copy index is the right colour index. In every sector with τ + n ≡ 0 (mod 3) the number of copies is dim C times the number of values m with 2m + τ ≡ 0 (mod 3), and in the other sectors it is 0 (B18, recomputed in all tested cases). The three copies of a spin-½ colour triplet are three because the triplet has three dimensions. In the textbook, the number of generations and the number of colours are separate inputs. Candidate 3.
- **S-24. N21b** (2341–2379). *Case:* K = G/H, product projections. Instance. **CONFIRMED.**
- **S-25. N21c** (2381–2460). *Case:* the normalized generators; periods 4π, 4√3·π, 2π; rank 4. Instance; recomputed. **CONFIRMED.**
- **S-26. N23b** (2573–2603). *Case:* product paths, without restriction; for the quotient, ⟨h₂⟩. *Outside:* H with h₁, as in S-12. **CONFIRMED.**
- **S-27. N24a** (2607–2651). *Case:* the event part, against parametrized paths x^μ(λ) with no sign condition on dx⁰/dλ (Stueckelberg 1941; Feynman 1949; Schwinger 1951). The statement and its kind only; special relativity is not the subject here. *Outside:* the internal part in G/H. Textbook path sums on a group manifold and on spaces with several classes of closed paths exist, for a spinning or rigid body and for identical bodies (Schulman, Phys. Rev. 176, 1558 (1968); Laidlaw and DeWitt, Phys. Rev. D 3, 1375 (1971)), not for colour and charge. N24a is a DEFINITION and gives no value to a path. **CONFIRMED.**
- **S-28. N24b** (2686–2721). *Case:* K̃ = G, K = G/H, degree 9. Instance. **CONFIRMED.**
- **S-29. N25a** (2814–2842). *Case:* K = G/H in the definition of a tangent space. Instance. **CONFIRMED.**
- **S-30. N25b** (2846–2886). Instance. **CONFIRMED.**
- **S-31. N26a** (2890–2923). *Case:* finite H, dim G/H = dim 𝔤 = 12. Instance. **CONFIRMED.** *Addition:* as in section 3, the textbook's own 12 = 8 + 3 + 1 is SU(3) × SU(2)_L × U(1)_Y.
- **S-32. N26b** (2927–2971). *Case:* h₁^a h₂^b; w ↦ ζ^{2a}w for one generator at two representatives, and w ↦ ζ^{−2a}w for one tangent vector; the fixed part has dimension 10. Instance; recomputed. **CONFIRMED.**
- **S-33. N27a** (MODEL PREMISE; 3012–3050). As S-22: the shared part is no coordinates for flavour and inertia. The textbook gives none to spin, colour and charge either, against 1 + 3 + 8 in the document. Codex's p_μp^μ = −m²c² is checked only as the textbook's statement. **CONFIRMED.** Candidate 1.
- **S-34. N27b** (3054–3100). *Case:* r = 3, V = ℂ⁶, multiplicity space W̄. Instance. **CONFIRMED.** Addition as in S-23.
- **S-35. N27b′** (3104–3166). *Case:* r = 3, dim V = 6; Codex's (ii) and (iii) were recomputed. Instance. **CONFIRMED.**

---

## 5. The 19 AGREES (the sample is marked)

- **AG-1. N1a** (MODEL PREMISE; sample; 317–347). *The textbook's statement on the same item:* in special relativity the events form a four-dimensional real affine space; an inertial frame and an origin name each event by (ct, x, y, z) ∈ ℝ⁴ (Einstein 1905, §1; Minkowski 1908). *Kind:* a postulate of special relativity; the coordinates are a definition. Codex's dictionary needs a choice of origin and frame. The further structure (affine, metric, orientation) is what N1c leaves NOT STATED ON FILE; Codex says so (2.1, B1). **CONFIRMED.**
- **AG-2. N1b** (351–376). x⁰ = ct, three coordinates of place. **CONFIRMED.**
- **AG-3. N4a** (560–579). The order of coordinates differs, (ct, x, y, z) against (x, y, z, ct). The opposite orientation is in the document's prose (S4, DIFFERENCE), not in N4a. **CONFIRMED.**
- **AG-4. N4b** (sample; 583–619). det diag(1, 1, 1, c) = c; inverse for c ≠ 0; image ℝ³ × {0} for c = 0. **CONFIRMED.**
- **AG-5. N4c** (623–647). **PARTLY.** The role agrees: c names the speed by which t becomes the length coordinate s. The value 299 792 458 m/s, exact by definition (SI, 9th ed., §2.2), is the textbook's. N4c names C as the register's fixed value and says that "its value is not used or checked here". So Codex's dictionary C = c identifies a value the document does not state. Codex itself says the register's A6 could not be checked.
- **AG-6. N6a** (750–789). n² − 1; 2 + 6 = 8; SU(2) ≅ S³ through its first column. **CONFIRMED.**
- **AG-7. N9a′** (sample; 857–878). **CONFIRMED.**
- **AG-8. N9b** (882–907). Recomputed. **CONFIRMED.**
- **AG-9. N9c** (911–942). Recomputed for a, b from −4 to 4. **CONFIRMED.**
- **AG-10. N12** (sample; 1361–1392). The ordered product of the displacements; the empty product is e. **CONFIRMED.**
- **AG-11. N13a′** (1444–1500). n²/R_E², T = ±1/√2, n²/(2R_E²); recomputed. **CONFIRMED.** Note: for U(1) of charge the textbook takes the charge itself as the generator, with eigenvalues n (in units e/3); it does not normalize it by a trace. N13a's choice of i is that one.
- **AG-12. N16b** (1754–1792). **CONFIRMED.**
- **AG-13. N17a** (sample; 1863–1893). **PARTLY.** The condition F(gh) = χ(h)·F(g) and Codex's convention χ_other = χ⁻¹ agree. The textbook's equivariant functions, which correspond to sections of an associated complex line, are continuous or smooth (Nakahara, chapter 9). N17a asks for neither continuity nor a derivative; the document says so itself (S17, DIFFERENCE (4)). So the document's class is wider. Textbook physics instances of twisted waves, in other roles: Bloch waves, ψ(x + a) = e^{ika}ψ(x) (Bloch, Z. Phys. 52, 555 (1929)); waves on spaces with several classes of closed paths, multiplied by a character of π₁ (Laidlaw and DeWitt 1971); and the rotational states of a molecule with identical nuclei, which split into sectors unchanged or changed in sign under the exchange (Dennison 1927, on file, below).
- **AG-14. N17c** (1944–1988). Both statements on F, and the one-form statements with a metric kept by right multiplication. Codex's word for "carried back" is not copied. **CONFIRMED.**
- **AG-15. N21a** (2315–2337). **CONFIRMED.**
- **AG-16. N22** (sample; 2464–2506). Recomputed. **CONFIRMED.**
- **AG-17. N23a′** (2536–2569). **CONFIRMED.**
- **AG-18. N24a′** (2653–2682). **CONFIRMED.**
- **AG-19. N27c** (sample; 3170–3240). (conj M)⁻¹ = Mᵀ for unitary M, and the same wave in the two bases; recomputed. **CONFIRMED,** with this precision. The agreement is on the mathematics: a passive change, and the overlap of two orthonormal bases of one space. In the textbook, V_CKM = U_uL†U_dL is the overlap of the mass bases of the up-type and down-type left-handed quarks. Those bases diagonalize two mass matrices on one generation space, and the matrix enters the charged weak transition, ū_L γ^μ V_CKM d_L (Kobayashi and Maskawa, Prog. Theor. Phys. 49, 652 (1973)). The document has neither the mass matrices nor the transition, and it does not define T, so whether its two bases are bases of one W is not stated (N27c; N27d NOT FIXED). Codex says both (C8, B33).

---

## 6. List A (Codex lines 3346–3676)

All 22 entries are CONFIRMED as statements about the document's particular objects. Notes are added where textbook physics has the same mathematics in another role.

| Entry | Verdict | Note |
|---|---|---|
| A1 the seven-space declaration (N2a) | CONFIRMED | |
| A2 E × G/H as the Geometry (N2b, N3a, N7) | CONFIRMED | See section 3, the number 16. |
| A3 16 = 4 + 3 + 8 + 1 and 13 (N3b, N5a, N5b, N18a, N26a, N27a) | CONFIRMED | The textbook's 16-dimensional principal bundle (B15) is a different object. |
| A4 h₁ | CONFIRMED | h₁ acts as diag(ζ, ζ⁻¹) on every spin-½ colour singlet, the neutron with Q = 0 included, so no textbook kernel holds it. |
| A5 the stabilizer of nine elements, not normal | CONFIRMED | In another role: the point groups of rigid bodies (S-9). |
| A6 not a product, no G-equivariant injection, yet a product as a bare manifold (N9h) | CONFIRMED for H | The same three statements hold for ⟨h₂⟩ in place of H, and there they are the textbook's. (SU(3) × U(1))/⟨(ζI₃, ζ)⟩ ≅ U(3) is not formed factor by factor (projections of 3 and 3 elements against 3), and U(3) ≅ SU(3) × U(1) as a bare manifold, through V ↦ (V·diag(1, 1, det V⁻¹), det V) (script). What is particular to the document is h₁ and the construction with Λ and Θ. |
| A7 the eight returns | CONFIRMED | The second row is the textbook's (closed paths in U(3), which the textbook ties to the allowed magnetic charges: Goddard, Nuyts and Olive, Nucl. Phys. B 125, 1 (1977)). |
| A8 R_S, R_C, R_E as lengths | CONFIRMED | The textbook's lengths of internal circles belong to Kaluza–Klein theory, not compared. Its strength constants are dimensionless (S-15). |
| A9 the 56-parameter family | CONFIRMED | Same structure for a rigid body with a three-fold axis (S-17). |
| A10 the numerical metric of N15b | CONFIRMED | Numbers recomputed (section 2). |
| A11 the wave on E × G/H, nine representatives, labels | CONFIRMED | |
| A12 the chosen character | CONFIRMED | In another role: the character fixed by nuclear spin for molecules with identical nuclei (AG-13). |
| A13 no ordinary scalar spin-½ colour-singlet sector | CONFIRMED | Recomputed for every tested n. |
| A14 three copies from H | CONFIRMED | Copy index = right colour index (S-23). |
| A15 sectors with no copies | CONFIRMED | In another role: rotational levels that are absent for a molecule whose identical nuclei have spin 0 (from memory). |
| A16 the periodic directions | CONFIRMED | |
| A17 the three tori | CONFIRMED | |
| A18 the path domain in E × G/H | CONFIRMED | |
| A19 the finite-step version | CONFIRMED | |
| A20 the spin directions that depend on the representative | CONFIRMED | In another role: the axes of a body fixed only up to its point group. |
| A21 copies and flavour | CONFIRMED | |
| A22 roles with no coordinates | CONFIRMED | Codex's word "attempt" is its own; the document's statement is that the copies are coefficients of the wave, and that they are the flavours is the site's statement (N18b). The textbook gives no continuous coordinates to spin, colour and charge either (S-22). |

---

## 7. List B (Codex lines 3680–4983)

Every entry is a statement the textbook makes and the document does not have; each was checked as such. Entries from special relativity (B1 to B6, B28 to B31, B35) are confirmed as the textbook's statements, with no derivation written.

| Entry | Verdict | Note |
|---|---|---|
| B1 affine events; B2 flat metric; B3 Lorentz changes; B4 the Poincaré group and SL(2, ℂ) → SO⁺(3,1), kernel {±I₂}; B5 spin of a massive particle, the little group and the rotation W(Λ, p); B6 massless particles, ISO(2) | CONFIRMED | Special relativity: statements only. |
| B7 the angular-momentum spectra | CONFIRMED | |
| B8 3 ⊗ 3̄ = 1 ⊕ 8, 3 ⊗ 3 = 3̄ ⊕ 6, 3 ⊗ 3 ⊗ 3 = 1 ⊕ 8 ⊕ 8 ⊕ 10 | CONFIRMED | Dimensions 9, 9, 27 add up. |
| B9 dim C(p, q) and the centre exponent p + 2q ≡ p − q | CONFIRMED | Recomputed. |
| B10 U(1) of charge; Q/e = T₃ + Y | CONFIRMED | |
| B11 SU(2)_L on weak doublets | CONFIRMED | |
| B12 the element (ζI₃, −I₂, e^{iπ/3}) of order 6 and its four subgroups | CONFIRMED | Recomputed: it acts as 1 on Q_L, u_R, d_R, L_L, e_R and the Higgs doublet (integer hypercharge Ŷ = 1, 4, −2, −3, −6, 3); its order is 6. |
| B13 the common kernel ⟨h₂⟩ | CONFIRMED | Recomputed inside the 27-element group generated by (Δ, I₃, 1), (I₂, ζI₃, 1) and (I₂, I₃, ζ). |
| B14 the kernel of the left action is ⟨h₂⟩ | CONFIRMED | A consequence of the document's mathematics that no item states (section 2). |
| B15 group dimensions against amplitude dimensions; a principal bundle of dimension 16 | CONFIRMED | Precision: on the principal bundle the amplitude changes under the whole group; on E × G/H the wave is unchanged only under the finite H (section 3). |
| B16 π₁(G/H) ≅ ℤ/3 × ℤ | CONFIRMED | Recomputed. The part a = 0 is ℤ = π₁(SU(2) × U(3)). |
| B17 the characters of ℤ/3 × ℤ | CONFIRMED | |
| B18 the general fixed-vector test | CONFIRMED | Recomputed in all 4,095 tested cases. Codex's name for m is not copied. |
| B19 Peter–Weyl on G/H | CONFIRMED | |
| B20 the invariant measure | CONFIRMED | |
| B21 the Laplacian, and j(j+1)/R_S² + C₂(p,q)/R_C² + n²/R_E² | CONFIRMED | Casimir values recomputed. |
| B22 Hilbert space, rays, probabilities | CONFIRMED | |
| B23 time evolution | CONFIRMED | |
| B24 what fixes a step table | CONFIRMED | |
| B25 the finite path sum | CONFIRMED | |
| B26 Trotter, the sliced integral | CONFIRMED | |
| B27 Feynman–Kac | CONFIRMED | |
| B28 relativistic energy; B29 relativistic action; B30 the Klein–Gordon and Dirac equations; B31 three meanings of a step back in t | CONFIRMED | Statements only. |
| B32 the generation space ℂ³ ⊗ ℂ² ⊗ ℂ³, 18 | CONFIRMED | |
| B33 mass matrices, V_CKM | CONFIRMED | |
| B34 neutrino mixing | CONFIRMED | |
| B35 inertia of a composite; F_∥ = γ³ma_∥, F_⊥ = γma_⊥ | CONFIRMED | Statements only. |
| B36 electric response | CONFIRMED | |
| B37 the excluded response | CONFIRMED | Not compared, as it should be. |

**Textbook statements on these subjects that list B does not have (additions of this check, from memory unless said).**
- **B-a. The orientation space of a rigid body** is SO(3)/Γ, or SU(2)/Γ* for half-whole angular momentum, with Γ a finite point group that is not normal. Its rotational waves are functions on SO(3) that are unchanged, or changed by a character, under the body's symmetries. The number of times a level of angular momentum J occurs is the dimension of a fixed or twisted subspace of the right index. Its inertia tensor is the left-invariant metric (Landau and Lifshitz, Mechanics, §32; Quantum Mechanics, §§103 and 105; Wilson 1935). This is the mathematics of N9i, N15a, N17a to N17c and N18b in another role. The document's SU(2)/⟨Δ⟩ of N9h(c) covers SO(3)/C₃, the orientation space of a body with a three-fold axis, twice (⟨−Δ⟩ ≅ ℤ/6 is the preimage of C₃). **On file, read at source:** Dennison, Proc. R. Soc. Lond. A 115, 483 (1927) (`READING_dennison_1927.md`, THROUGH A MODEL). There the rotational states of the hydrogen molecule "are divided due to the homopolar character of the molecule into two groups" that do not combine, in the proportion 1 to 3.
- **B-b. Invariant forms and strength constants.** The Ad(G)-invariant inner products on the Lie algebra of a compact gauge group are one positive multiple of the trace form for each simple factor and one positive number for each U(1). Their constants are the measured strengths (Weinberg 1996, vol. II, §15.2). This is N13a's family (dimension 3, script), with the textbook's factors colour, weak isospin and hypercharge.
- **B-c. The global form for colour and charge**, (SU(3) × U(1))/ℤ/3 ≅ U(3) (Tong 2017).
- **B-d. Spin and internal groups** (Coleman and Mandula, Phys. Rev. 159, 1251 (1967)). The Lie algebra of the symmetries of a relativistic scattering theory, under its hypotheses, is the Poincaré algebra plus an internal algebra whose elements commute with it. *Kind:* a result derived from the postulates of relativistic scattering. The document's 𝔤 = su(2) ⊕ su(3) ⊕ iℝ is a direct sum, so its spin part commutes with colour and charge. Its joining by h₁ is a finite identification, which that theorem, a statement about Lie algebras, does not address. The document has no scattering theory, so nothing is compared.
- **B-e. Rotation by 2π acts as −1 on half-whole spin** (observed with neutrons, Rauch and others 1975; Werner and others 1975; not on file). An agreement: −I₂ ∉ H, and (−I₂, I₃, 1) acts on G/H as a non-identity map.
- **B-f. Kaluza–Klein theory** gives internal directions as coordinates of points, with lengths, and the least dimension, 7, of a compact space whose isometry group contains SU(3) × SU(2) × U(1) (Witten 1981; for example the product of the complex projective plane, the 2-sphere and the circle, 4 + 2 + 1). It is general relativity in more dimensions: **not compared.**
- **B-g. The number of colours and the number of generations are separate inputs** of the textbook. The first rests on the two-photon decay rate of π⁰ and on the ratio of e⁺e⁻ → hadrons to e⁺e⁻ → μ⁺μ⁻; the second on the observed families and on the Z width. On file: N_ν = 2.9840 ± 0.0082, LEP and SLD (Phys. Rept. 427, 257 (2006), eq. 7.8; `READING_lep_zpole_2006.md`, read at source, THROUGH A MODEL: R_inv divided by the Standard Model ratio). Also the π⁰ mean life (8.43 ± 0.13) × 10⁻¹⁷ s (O-080, LISTED ONLY; the textbook's step from it to the number of colours is not on file).
- **B-h. Path sums on spaces with several classes of closed paths**: the sum splits into classes, each multiplied by a character of π₁ (Schulman 1968; Laidlaw and DeWitt 1971). This bears on N24b with B16 and B17: the document gives no value to a path (N24c), so nothing is compared.
- **B-i. The magnetic charges allowed by a gauge group** are fixed by its closed loops, that is by π₁ of its global form (Goddard, Nuyts and Olive 1977). This is the textbook's use of the returns of A7's second row.

---

## 8. List C (Codex lines 4987–5176)

- **The opening: "No direct contradiction is established by the supplied N items."** **CONFIRMED.** This check found none.
- **C1. A stabilizer of nine elements against a kernel of three.** **CONFIRMED.** *Addition:* the two sides agree on the group that acts. The kernel of the document's left action is ⟨h₂⟩, equal to the textbook's common kernel, so both act by G/⟨h₂⟩ ≅ SU(2) × U(3) (section 2). The difference is not in the transformations but in the point space G/H and its stabilizer H ⊋ ⟨h₂⟩.
- **C2. A subgroup that is not normal against a central quotient.** **CONFIRMED.** *Addition:* textbook physics also divides by subgroups that are not normal, to form point spaces: the orientation space of a rigid body (B-a). For the gauge groups the textbook's subgroups are central, as Codex says.
- **C3. Twelve real dimensions against amplitude dimensions.** **CONFIRMED.**
- **C4. No ordinary scalar spin-½ colour-singlet sector.** **CONFIRMED.** *Addition:* the twisted scalar sector of kind (c) has exactly one copy for each charge with 3 | n (section 2), and the textbook has three lepton generations. This is a difference only on the reading in which the lepton wave is that twisted scalar, which the document does not state (N17d NOT FIXED). The site's three lepton copies come from twisted one-forms (N27e, NOT STATED ON FILE). Candidate 6.
- **C5. Three copies against three generations.** **CONFIRMED.** *Addition:* in the document's sector the number 3 is the dimension of the colour triplet (W = e₂ ⊗ ℂ³). In the textbook, the number of generations and the number of colours are separate inputs (B-g). Candidate 3.
- **C6. A step back in t.** **CONFIRMED** (special relativity: statements only).
- **C7. The 56-parameter family against chosen invariant forms.** **CONFIRMED.** *Addition:* the forms the textbook uses for a gauge group are the Ad(G)-invariant ones, the three-parameter family of N13a (B-b). It uses Ad(Γ)-invariant forms with Γ finite and not normal for rigid bodies (S-17).
- **C8. A passive change of the copy basis against a physical transition.** **CONFIRMED** (AG-19).
- **"Observational consequences of List C."** **CONFIRMED.** The document fixes no metric (N15c), no kind of wave (N17d) and no equation of change, so its items give no number to set against an observation.

---

## 9. List D (Codex lines 5180–5292)

**D1, the 12 rows: the document's sentence for each.**

| Row | The textbook's statement | Where the document uses it | Verdict |
|---|---|---|---|
| N1a, N1b: E = ℝ × ℝ³ | events of special relativity | S1 (the register's A1, "M3,1"), N1a citing the register's footnote, 9.2 line 428 and the Lean line 448. The symbol M^{3,1} is the textbook's name for the flat space of signature (3,1); the document takes from it only the number of directions and says so (S1, DIFFERENCE) | CONFIRMED |
| N4a: s = ct | x⁰ = ct | S4 (bridge index, line 260) | CONFIRMED |
| N4c: c = C | the speed of light | S4 and N4c (9.2 line 412, "Set c = C") | CONFIRMED |
| section 0, N9a: SU(2) for spin | the spin group | section 0 ("in the site's order: spin, colour, electric"), from S7 and S9 (9.1 lines 324 and 326; 9.2 line 340) | CONFIRMED |
| section 0, N9a: SU(3) for colour | the colour group | the same | CONFIRMED |
| section 0, N9a: U(1) for charge | the U(1) of charge | the same; section 0, "θ the electric angle" | CONFIRMED |
| N13a: T_j = σ_j/2, T′_a = λ_a/2 | the Pauli and Gell-Mann matrices | N13a ("One choice ..."), under S13 and S14. The matrices are named after their authors; they are not called the textbook's | CONFIRMED |
| N13a: 2·tr(T_iT_j) = δ_ij | the usual normalization | S13 (dimensions line 228) and S14 (Article 4.3 line 267) | CONFIRMED |
| N17e: uⁿS for a spin-½ colour singlet, n = −3 or 0 | the lepton charges −e and 0 | S17 (c), with N17e quoting Article 4.3 line 292 | CONFIRMED |
| N18b: uⁿ(S ⊗ U) | a spin-½ colour triplet | N18b quoting Article 4.1 line 248, under S18 and S19 | CONFIRMED |
| N18b: n = 3Q/e | the integer normalization of charge | section 0 (noted there as not part of the mathematics); S2, DIFFERENCE (5) (dimensions line 228; 9.2 line 347); N18b (Article 4.1 line 248) | CONFIRMED |
| N27c: M = U_u†U_d | the overlap of two mass bases | S27, N27c quoting 9.2 line 402 | CONFIRMED |

- **D2** (mathematics with its source named: N5c, N6a, N9f, N11b, N13b, N22). **CONFIRMED;** the document names Brouwer and Hatcher, Cartan and Hall, Lee, Hatcher, Hopf–Rinow and do Carmo, and Hall.
- **D3** (shared mathematics, 27 rows). **CONFIRMED;** each row is standard mathematics that the item proves.
- **D4** (h₁, H, E × G/H, the three lengths, N15b's metric, the lepton character, copies as flavours: no textbook source). **CONFIRMED.**
- **D5** (m = E_rest/C², named and not used, N18c and N27f). **CONFIRMED.**
- **Nothing to add to list D.** No textbook statement was found that the document's mathematics uses without naming it, beyond these rows.

---

## 10. The differences that stand: the textbook's premise, the observation, statement or reading

**Difference 1. An internal point space over every event, and 16 continuous arguments** (N2b, N3a, N7, MODEL PREMISE; N16a; N18a, N27a, MODEL PREMISE).
- (1) *The textbook's premise:* the internal attributes of a particle are labels of finite-dimensional representations. Its wave is a function of the four coordinates of an event, with values in the product of the representation spaces (spin ℂ^{2j+1}, colour ℂ³ or another representation of SU(3), charge a U(1) label n), with an index for the generation. *Kind:* postulates of the textbook's particle description (Wigner 1939 for spin; Greenberg 1964 and Han and Nambu 1965 for colour), the representations chosen to fit observed states.
- (2) *The observation that could decide:* whether states exist in sectors that functions on G/H hold and the textbook's list does not. One example is a spin-½ colour-triplet sector with n = 5 (charge 5e/3), which is in N18b's class n ≡ 2 (mod 3) and has three copies there; another is a colour sextet of spin ½ with n = 1 (6 copies). The textbook's list has no such elementary state; the document's functions on G/H include them. **Not on file.** The free-quark searches (O-006, LISTED ONLY) and Lee and others 2002 (O-004, O-005, read from the primary: "no drops further than 0.15 e from the nearest integer") bear on free fractional charges, which is a different question.
- (3) *Statement or reading:* the point space and its 16 arguments are statements of the document (MODEL PREMISES, by the author's decision S3). Whether every function on G/H is a wave of the world is not stated (N17d NOT FIXED), so the observation in (2) decides only once the document states it.

**Difference 2. The subgroup divided by: h₁, the stabilizer, the returns that need spin, π₁** (N9a to N9i, N11c, N11d, N24b; Codex A4 to A7, B13, B14, B16, C1, C2).
- (1) *The textbook's premise:* a transformation of spin, colour and charge is identified with the identity exactly when it acts as the identity on every observed state. The group that acts is the quotient by that kernel, a central subgroup, here ⟨h₂⟩. There is no internal point space and no stabilizer. *Kind:* a definition, with the kernel derived from the observed charges and colours (B13).
- (2) *The observation:* the kernel ⟨h₂⟩ rests on the charges of colour triplets (n ≡ 2 mod 3) and of colour singlets (3 | n). **On file, read from the primary:** Lee and others 2002 (O-004, O-005), and D0 2014 and CDF 2013 on the top charge (O-007 to O-010, THROUGH A MODEL). Both sides give the same here: H contains h₂, and the document's sectors need τ + n + s ≡ 0 (mod 3). They do not decide. For h₁ itself the document's mathematics gives, in every sector, a selection of the values of m in the right index (2m + τ + r ≡ 0 mod 3), and with it the number of copies (B18). An observation of the number of copies sector by sector could decide once the document fixes which sectors are waves (Differences 3 and 4). **Not on file** for h₁.
- (3) *Statement:* h₁, h₂ and H are the site's definition taken into the document (N9a DEFINITION, under N2b MODEL PREMISE). The kernel ⟨h₂⟩ of the left action and π₁(G/H) ≅ ℤ/3 × ℤ are consequences of the document's mathematics that no item states (Codex B14, B16; confirmed).

**Difference 3. Copies tied to the colour dimension against an independent number of generations** (N18b, N27b, N27e; C5).
- (1) *The textbook's premise:* three generations is an input, independent of the number of colours, which is another input. *Kind:* both are observations fitted by the textbook's model (B-g).
- (2) *The observation:* the number of generations, N_ν = 2.9840 ± 0.0082 (LEP and SLD 2006, **on file, read at source**, THROUGH A MODEL), and the number of colours (π⁰ mean life, O-080, **LISTED ONLY**; the step to the number of colours is not on file). Both are 3, so they do not decide. A sector with a colour representation of dimension other than 3 and with observed generations would decide; none is observed.
- (3) *Reading:* the three copies are mathematics of the document (N18b). That they are the flavours is the site's statement (9.1 line 328; 9.2 line 319), not mathematics. The number of copies for the Geometry as a whole is NOT STATED ON FILE (N27e).

**Difference 4. One copy in the twisted scalar sector of S17(c), against three lepton generations** (N17e; C4).
- (1) *The textbook's premise:* three lepton generations of each charge (e, μ, τ, and three neutrinos). *Kind:* an observation, taken as an input.
- (2) *The observation:* three charged leptons with distinct rest energies. **On file, read at source:** `READING_lepton_rest_energies.md` (Belle II, Phys. Rev. D 108, 032006 (2023); BESIII, Phys. Rev. D 90, 012001 (2014)) and `READING_delco_1978.md` (DELCO, Phys. Rev. Lett. 41, 13 (1978)); also O-047 to O-049 (LISTED ONLY) and O-069 (NAMED ONLY). The textbook gives 3. The twisted scalar sector gives 1 for each charge with 3 | n (N17e, recomputed).
- (3) *Reading:* the document does not state that the lepton wave is a twisted scalar of kind (c) (N17d NOT FIXED). The site's three come from twisted one-forms (Article 4.3 line 239), which the document does not work out (N27e, NOT STATED ON FILE). So this is a difference only on that reading.

**Difference 5. A metric on internal points: lengths per radian** (N13a, N13b, N15a; N15c and N15d NOT FIXED; A8, A9, C7).
- (1) *The textbook's premise:* the invariant inner product on the Lie algebra of a gauge group is set by dimensionless strength constants, one per simple factor and one per U(1) (B-b), and no length is attached to an internal direction (outside Kaluza–Klein theory, not compared). The spin group has no such constant. *Kind:* the form is derived from Ad-invariance; the constants are observed.
- (2) *The observation:* none that the items decide; the document fixes no R from an anchor (N15d) and chooses no metric (N15c). On file, NAMED ONLY (O-071, O-072): α_s(m_Z) = 0.1180 ± 0.0009; g_s = 1.0583, g = 0.63811 and g′ = √(3/5) × 0.467453 at 1 TeV, THROUGH A MODEL. These are strengths of the textbook's interactions, not lengths. They bear on R_S, R_C, R_E only through a relation the document does not state. **Not on file** for the lengths.
- (3) *Statement:* N13a is a DEFINITION (the site's metric for a calculation); N15a is MATHEMATICS; which metric is the Geometry's is NOT FIXED.

**Difference 6. Spin as an internal factor** (N2b; section 0; Codex B4, B5; B-d).
- (1) *The textbook's premise:* the spin group is the rotation part of the double cover of the Lorentz group. It acts on events and on spin amplitudes together, and it carries no internal coordinate. *Kind:* a postulate of special relativity with quantum theory (Wigner 1939); special relativity is not worked here.
- (2) *The observation:* none that the items decide; the document states no relation between its spin factor and rotations of x, y, z. **Not on file.**
- (3) *Statement:* the spin factor of G is the site's naming (section 0). That it acts on G/H only, and on E not at all, is what the items state; a relation to rotations of E is not stated. So this is a difference in what each side has, not a contradiction.

---

## 11. Limits of this check

- No textbook place was read at a source; all are from memory, and the chapter numbers may be off.
- The SILENT (11) and THE DOCUMENT STATES NOTHING (10) verdicts were not checked one by one. Two notes bear on them. N9a (SILENT): the mathematics of a quotient by a finite subgroup that is not normal has a textbook physics counterpart in another role (B-a). N9h (SILENT): its three statements hold for ⟨h₂⟩, and there they are the textbook's U(3) (A6).
- The site's pages, Article 2.6 and article 8.13 were not read (as for Codex).
- The earlier textbook comparison of version 0.1 was not read.
- The multiplicities were tested for 2j ≤ 4, seven colour representations, n from −6 to 6 and all nine characters. Codex's formula follows in general from the character average over H; these cases test it.

*Written by Claude.*
