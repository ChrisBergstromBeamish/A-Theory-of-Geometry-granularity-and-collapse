# Second check of Codex's textbook findings on conservation (axiom A3)

18 December 2026. Written by Claude (a second, independent checker; not the lead).

**What was checked.** Codex's comparison of `CONSERVATION_MATH_UNDER_EACH_SENTENCE_v0.3.md` with textbook physics (`codex_check_v0.3/REPLY_textbook.md`, 2,989 lines; what Codex was asked: `codex_check_v0.3/MESSAGE_textbook.md`, its note and task). Codex's totals: 116 items; AGREES 58, AGREES IN A SPECIAL CASE 10, DISAGREES 5 (N1b, N20a, N21b, N34a, N42a), SILENT 18, THE DOCUMENT STATES NOTHING 22, NOT COMPARED IN THIS RUN 3; list C has three entries (C1, C2, C3) and a list of non-contradictions (C4).

**How.** The document was read whole first. N20a, N21b and N42a (and with them N1b and N34a) were worked out before Codex's blocks for them were opened; for every other finding the verdict line was read first, the item worked, and then Codex's block. Every number was recomputed in exact arithmetic (Python `fractions`, `sympy`). The scripts are kept in `check_scripts_textbook/`: `check_c1_c2_c3.py` (list C and the items behind it) and `check_sample_agrees.py` (the identities behind the sampled agreements and the special cases); every result they gave is written below.

**What this is not.** It does not say which side is right. Agreement with a textbook is not a result here, and a difference is not an error. Nothing in the document is weakened, changed or filled in, and no wording is proposed. General relativity is left out: N3a, N4c and N17c (NOT COMPARED IN THIS RUN) are not taken up; the physical role of the clock rate f is not compared; the COMPARISON SIDE item is not discussed. No web was used: every textbook place below is from memory and could not be checked against the book; the observations named "on file" were checked in `fixing/OBSERVATIONS_ON_FILE_v0.1.md`, `fixing/readings/READ_AT_SOURCE.json` and the document's own OBSERVED items.

**Verdicts.** CONFIRMED, WRONG (with what is right), PARTLY (with which part), NOT CHECKED (with why).

**Words.** Electrodynamics is named by its objects: "the theory of the electric and magnetic vectors", shortened below to "the E-B theory"; E and B are its electric and magnetic vectors at a place and a moment. Codex's own titles and symbols are not copied where they hold a word this work does not use.

---

## 1. Summary

**Tally: 132 findings of Codex checked. CONFIRMED 125, PARTLY 7, WRONG 0, NOT CHECKED 0.** By part: the five DISAGREES and list C, 9 (all CONFIRMED); the ten AGREES IN A SPECIAL CASE, 10 (8 CONFIRMED, 2 PARTLY); list A, 36 rows (34 CONFIRMED, 2 PARTLY); list B, 20 entries (all CONFIRMED); list D, 36 rows (34 CONFIRMED, 2 PARTLY); a sample of the AGREES, 21 (20 CONFIRMED, 1 PARTLY). Every formula and every small instance Codex gives came out right when recomputed. The places it names are from memory; none was read at a source.

**The five DISAGREES are two differences.** N20a and N42a carry C1; N21b carries C2; N1b and N34a are the conjunction of A3's items and carry both. C3 (N30c, baryon number) is a third, conditional difference that Codex keeps at AGREES IN A SPECIAL CASE for the item.

| # | Finding | Verdict | One line |
|---|---|---|---|
| D-1 | N20a DISAGREES (C1) | CONFIRMED | Exact on the reading in which Z(T) holds only places and real amounts of energy; for a point charge the equal energy density holds for the outside part only, exact for a charge spread over a region (2.1). |
| D-2 | N42a DISAGREES | CONFIRMED | Codex's difference is N20a's. The at-once part has a second exact counter-statement on a narrower reading, from the textbook's retarded solutions; Codex gives that textbook statement and draws no difference from it (2.2). |
| D-3 | N21b DISAGREES (C2) | CONFIRMED | Exact on the reading in which no member of item 4's sum is a pulse of light. A two-body form (emitter and absorber) is sharper and needs no closure condition (2.3). |
| D-4 | N1b DISAGREES | CONFIRMED | The conjunction holds N20a and N21b; nothing further (2.4). |
| D-5 | N34a DISAGREES | CONFIRMED | N34a is N1b ("A3 is taken as given: N1b"); the same two differences once more (2.4). |
| C1 | list C, C1 | CONFIRMED | As D-1. |
| C2 | list C, C2 | CONFIRMED | As D-3; "\|p\| = E/c" is exact for the plane-wave pulse taken per unit area; any nonzero p suffices. |
| C3 | list C, C3 | CONFIRMED | Conditional, as Codex says: item 5 speaks only of collapses; the textbook's ΔB = 3ν is a change under its time evolution (2.5). |
| C4 | list C, C4 | CONFIRMED | Each of the ten is not a contradiction on the supplied mathematics (2.6). |
| S-1 | N4a special case | PARTLY | The case is right; the same reading that makes N21b a DISAGREES makes N4a with N9a's three kinds one too, which Codex does not draw (3). |
| S-2 | N9a special case | CONFIRMED | Note: the document does not say whether its binding entry is the potential energy of the bound arrangement or its whole deficit; the textbook's two differ. |
| S-3 | N14b special case | CONFIRMED | Chain rule; the interval product needs constant rates; "E/ω invariant" uses Planck's relation (list D addition). |
| S-4 | N21c special case | CONFIRMED | The dictionary also needs T an inertial time and p_i the textbook's momentum (O14 open). |
| S-5 | N22a special case | CONFIRMED | Note: the textbook's centre of energy uses total energies; the document's E_A, E_B are rest energies in a toy with no motion. |
| S-6 | N27a special case | CONFIRMED | The only added condition is P₀ ≥ 0; ρ in (0, 1) and fixed amounts are the item's own hypotheses. |
| S-7 | N30a special case | CONFIRMED | |
| S-8 | N30c special case | CONFIRMED | Charge: the textbook's charge sectors; baryon number: C3. |
| S-9 | N32a special case | PARTLY | As S-1. |
| S-10 | N39a special case | CONFIRMED | The dictionary needs C = c. |
| A | list A, 36 rows | 34 CONFIRMED, 2 PARTLY | PARTLY: N12a and N40b (the item gives no physical description of where energy sits); N41a and N41b (no mathematics; the textbook has changes at one moment) (4). |
| B | list B, B1 to B20 | 20 CONFIRMED | Two textbook statements added (5). |
| D | list D, 36 rows | 34 CONFIRMED, 2 PARTLY | PARTLY: the rows N21d to N21e and N21g, whose import the document names (Codex says so under its own table). One addition: Planck's relation in N14b (6). |
| AG | 21 AGREES sampled | 20 CONFIRMED, 1 PARTLY | PARTLY: N33a, the one AGREES on a MODEL PREMISE: the dictionary must say which textbook quantity 𝓜 is in the textbook's quantum theory (7). |

---

## 2. The five DISAGREES and Codex's list C

### 2.1 C1: N20a, a force as a function of the places and amounts of energy at one moment

**(a) Worked first, before Codex's block.**
- *What N20a states* (MODEL PREMISE): "Each force F_i(T) is a function of the arrangement at the moment T alone: there are maps Φ_i with F_i(T) = Φ_i(Z(T)) at every T, where Z(T) holds the places and the amounts of energy at T." It is the document's reading of item 4's words "each force set by where the energy is at the same moment T" (S20, DIFFERENCE: "The sentence states no formula; N20a is its reading in the item's own words"); on file in this form in GEM-X2 (`Premise6Law`) and GRP Test 3.
- *What it leaves not stated*: the maps Φ_i, and what Z(T) holds, "which places: the bodies' centres or the places of their odds; which amounts" (N20b, NOT STATED ON FILE); whether an energy of light, or of the internal spaces, is an entry (section 9, item 16); the arrangement beyond its bodies and entries (O3); whose time T is across separated bodies (N20d, NOT FIXED).
- *The textbook's statement* on the same point: the force on a charge q at the place x(t) with velocity v(t) is F = q(E(x, t) + v × B(x, t)) (Lorentz 1895; Griffiths, *Introduction to Electrodynamics*, 4th ed., §5.1.2; both from memory). For a charge spread over a region with density ρ and current J, the force on it at t is ∫(ρE + J × B) d³x with the E and B at t (Griffiths §8.2.2, from memory). At one moment the E-B theory asks of its data only ∇·E = ρ/ε₀ and ∇·B = 0; the other two equations fix how the data change (Griffiths §7.3, from memory). So B and −B are both allowed data at one moment, with the same ρ, J and E.
- *The counter-statement I reached.* Take one moment, a charge distribution with current J and the vectors (E, B); and a second configuration (E, −B) with the same ρ, J. Places, velocities and so speeds, rest energies and energies of motion are equal; the energy density u = (ε₀/2)|E|² + |B|²/(2μ₀) is equal at every place (|−B|² = |B|²). The forces are ∫ρE + ∫J × B and ∫ρE − ∫J × B: they differ by 2∫J × B d³x. For a small charge q moving with v this is 2q v × B. Under N20a, read with Z(T) holding only places and real amounts, the two configurations have one Z(T) and so one force: F = Φ(Z) for both. So F(+) − F(−) = 0 against F(+) − F(−) = 2q v × B ≠ 0 whenever q ≠ 0 and v × B ≠ 0. Recomputed exactly (`check_c1_c2_c3.py`): q = e = 1.602176634 × 10⁻¹⁹ C (exact by definition), v = (1, 0, 0) m/s, B = (0, 0, 1) T, E = 0 at the charge: F(+B) = (0, −1.602176634 × 10⁻¹⁹, 0) N, F(−B) = (0, +1.602176634 × 10⁻¹⁹, 0) N, difference (0, −3.204353268 × 10⁻¹⁹, 0) N = 2e v × B, all exact; and 200 random rational cases give equal u and the difference 2q v × B.
- *Where the textbook's force has N20a's form.* (i) The E-B theory's own force is also taken at the same moment t: it is a function of the E-B theory's state at t (the charges' places and velocities and the vectors E and B at every place). The difference is not in the moment; it is in what the state at t holds: directions (of B, of v) that no real amount of energy carries. The magnetic part is perpendicular to v, (v × B)·v = 0, so it changes no amount of energy of the charge (Griffiths §5.1.2, from memory). (ii) The textbook's static pair forces are functions of the places and of the pair potential energies at that moment: for U_ij = k/r_ij (k = q_iq_j/(4πε₀) or −Gm_im_j), F_i = −∇_iU_ij = U_ij (x_i − x_j)/|x_i − x_j|² (checked symbolically, `check_c1_c2_c3.py`). These two are textbook statements on the point, given so that the reading is exact; they decide nothing.

**(b) Codex's argument, compared.** Codex's block (reply lines 775 to 824) and C1 (lines 2741 to 2784) give the same force, the same reversal B ↦ −B with "the same material positions, the same speeds, and equal electromagnetic energy density", and F(+) − F(−) = 2q_i v_i × B, with "A divergence-free magnetic initial configuration and its negative both satisfy the magnetic initial constraint." Its scope line: "The contradiction is with the restriction to equal places and energy amounts as sufficient input. N20b leaves open the detailed specification of the arrangement." All correct. One sharpening: Codex writes the force "on a point charge" together with "equal electromagnetic energy density". For a point charge the textbook's force uses the E and B of the other sources; if only those are reversed, the total energy density changes sign in its cross part (B_other·B_own)/μ₀ at places near the charge, and is equal only for the other sources' part. The statement is exact as written for a charge spread over a region with the whole B reversed, as in (a). The difference stands in either form. Codex also writes "the same speeds"; its formula keeps the same velocities.

**(c) The textbook's premise it rests on.** P1: *the state at one moment holds, besides the places and velocities of the charged bodies, the vectors E and B at every place, directions included, and the force on a charged body is q(E + v × B) at its place.* Kind: the force F = q(E + v × B) is a postulate of the E-B theory (Griffiths takes it as given, §5.1.2, from memory), its form fixed by the observed deflection of moving charges; that B and −B are both allowed at one moment is a result of the E-B equations (the two divergence equations are the only conditions on one moment's data).

**(d) The observation that could decide.** A charged beam of one velocity, sent through a magnetic configuration and through the same configuration with its direction reversed (the magnet turned round), all places, speeds and energy amounts the same. The textbook gives opposite magnetic deflections (the forces differ by 2q v × B); N20a on the reading with only places and real amounts gives one force for both. **On file: named only.** O-021, "Thomson 1897: beam deflections under electric and magnetic settings.", "NAMED ONLY (CITED)", "Charge divided by inertia through the charged-trajectory calibration (IMPORT)". Read at source on file: Gerlach and Stern 1922 and Phipps and Taylor 1927 register atoms deflected by a magnet. They do not decide on this reading: the textbook's energy of the atom's moment μ in B, −μ·B, has opposite signs for the two deflected parts (Griffiths, chapter 6, from memory), so Z differs between them.

**(e) Statement or reading.** N20a is a MODEL PREMISE, written as the document's reading of item 4's clause. The restriction that Z(T) holds no direction is a further reading, by Codex and by me; the document leaves what Z holds NOT STATED (N20b). The observation bears on exactly this: the reading of N20a in which Z(T) holds only places and real amounts of energy (whether or not the energy of the E-B configuration is among them). On a reading in which Z(T) holds a direction that reverses with B (the velocities, the momenta, the vectors E and B themselves), the textbook's force F_i = q_i(E + v_i × B) has N20a's form, at the same moment T.

**Verdict: CONFIRMED.** Exact on the reading named; the energy-density equality needs the sharpening in (b).

### 2.2 N42a: the at-once part

**(a) Worked first.** N42a (MODEL PREMISE): "N20a, as A3F item 4 states it ("Changes are at once.")". So its mathematics is N20a's, and C1 applies to it unchanged. Its own subject is the moment. The textbook's statement on it: with no light coming in from outside, the E and B at x at t are given by the charges' places and motions at the earlier moments t_r = t − |x − x′|/c (the retarded solutions; Liénard 1898 and Wiechert 1900; Griffiths §10.2.1 and §10.3; from memory). This gives a second exact counter-statement, on a narrower reading: Z(T) holding the places of the bodies and amounts that are functions of those places at T (rest energies, energies of motion, pair potential energies of the places at T), and no E-B configuration of its own. Two pasts that end in the same places at T, every body at rest at T: in one, body j has been at rest at x_j = (0, 0, 0) m; in the other it was at rest at (1, 0, 0) m and was moved to x_j less than 9/299792458 s before T. At x_i = (10, 0, 0) m the textbook gives, at T, the Coulomb vector of a charge at (0, 0, 0) m in the first and of a charge at (1, 0, 0) m in the second, magnitudes in the ratio 100/81 (exact, `check_c1_c2_c3.py`). Same Z(T) on this reading, two forces; under N20a, one force. On the reading in which Z(T) holds the E-B configuration's energy at every place, Z(T) differs between the two pasts, and the retarded solutions are not a counter-statement; what then remains is C1.
**(b) Codex's argument.** Codex's N42a block (lines 1866 to 1886) repeats C1 and writes: "The separate question of a detectable change at a distance is limited by the absence of the maps in N20b and N41a–N41b." It gives the retarded solutions as a textbook statement at N20a and in B8, and B8 also gives the right distinction ("Equal-time dependence of a sufficiently complete state and instantaneous influence between separated bodies are different mathematical conditions."). It draws no exact difference from the retarded solutions. Codex's difference for N42a is correct.
**(c) Premise.** P3: *with no light coming in, E and B at a place at t are fixed by the charges' places and motions at the moments t − R/c.* Kind: a result derived from the E-B equations together with a chosen condition (no incoming light; the advanced solutions solve the same equations).
**(d) Observation.** A change in the force on a charged body at distance R, registered within R/c after another body is moved. The textbook gives exactly none (with no incoming light, nothing changes at x_i before t₀ + R/c). N20a on the narrower reading gives a change at the moment of the move, of a size N20b leaves not stated; the author's msg_1515 (S41) says "(a) and (c) would be incredibly small, but they would be non-zero and instantaneous", and his (b) says that the instrument registers the movement only after the light time (N41b: NOT STATED ON FILE as mathematics). **Not on file.** On file and read at source: Fizeau 1849 (`READING_fizeau_1849.md`) registers the return time of light over a known path; both sides give the registering after the light time, so it does not decide.
**(e) Statement or reading.** N42a is the document's MODEL PREMISE N20a; the narrower reading of Z is mine.
**Verdict: CONFIRMED** (Codex's difference); the retarded form is an addition (section 8).

### 2.3 C2: N21b, the forces on the bodies add to zero at every moment

**(a) Worked first.**
- *What N21b states* (MODEL PREMISE): Σ_{i=1}^{N} F_i(T) = 0 at every T ∈ ℝ, for every N ∈ ℕ, zero and one included; it is A3F's own formula (S21). With N21c (dp_i/dT = F_i, A4, labelled IMPORT by PR), Σ_i p_i is the same at every moment (N21d; the moments must fill an interval, N21f).
- *What it leaves not stated*: which members the sum runs over beyond "the N bodies" (O3: the arrangement beyond its bodies and entries, NOT STATED ON FILE); what momentum is (O14, section 9, item 8); whether an energy of light is an entry (section 9, item 16); what sets the forces (N20b).
- *The textbook's statement*: for the charged bodies and the E-B configuration together, with the outer surface term zero, Σ_i F_i(t) = −d/dt (ε₀∫E × B d³x), and Σ_i p_i + ε₀∫E × B d³x is the same at every moment (Poynting 1884 for the energy; the momentum of the E-B configuration from Poincaré 1900 and Abraham 1903; Griffiths §8.2.2 and §8.2.3; all from memory). A body that takes in a pulse of momentum p gains p. A second textbook instance with no light taken in: for two charges moving at right angles, the magnetic forces on the two are not equal and opposite (Griffiths §8.2.1, from memory).
- *The counter-statement.* With N = 1 and no member for the pulse, N21b gives F_1 = 0 at every T, and so no change of p_1; the textbook gives Δp_1 = p ≠ 0. For a plane-wave pulse the textbook gives |p| = U/c per unit area (Griffiths §9.2.3, from memory); for U = 1 J that is 1/299792458 kg m/s = 3.33564095198152049575576714474919 × 10⁻⁹ kg m/s (exact fraction; 33 significant digits shown). The body's rest energy after taking in the whole pulse is √(M²c⁴ + 2Mc²U) (exact in the textbook; `check_c1_c2_c3.py`).
- *A sharper two-body form, needing no closure condition.* Let the arrangement be an emitter and an absorber, at distance R, and nothing else. The textbook: the emitter recoils by −p while emitting, during [T₁, T₁ + τ]; the absorber gains p while taking the pulse in, during [T₁ + R/c, T₁ + R/c + τ], the textbook saying that the pulse reaches it after R/c. For T₁ + τ < T < T₁ + R/c (τ < R/c): P_bodies(T) = −p ≠ 0, and the forces on the two bodies do not add to zero during either interval. N21b with no member for the pulse: F_emitter(T) + F_absorber(T) = 0 at every T, so P_bodies(T) = 0 at every T: the two changes of momentum come at one moment, equal and opposite. Exact difference: P_bodies(T) = −p against 0 for T in (T₁ + τ, T₁ + R/c). This is N20c's form (one change and its compensation at one moment exactly when the total is kept at every moment), against the textbook's third term for what it places in light between the two changes (Codex B9).
- *A bound behind Codex's "|p| = E/c".* For every E and B at a place, c|g| ≤ u, with g = ε₀E × B: u² − c²|g|² ≥ (ε₀²/4)(|E|² − c²|B|²)² ≥ 0, since |E × B| ≤ |E||B| (300 random rational cases checked exactly, and the equality case E ⊥ B, |E| = c|B| gives 0). So the textbook's pulse has c|p| ≤ U, with equality for the plane-wave pulse; for a pulse of finite energy the textbook gives c|p| < U (from memory: equality needs every wave vector of the pulse along one line). The difference with N21b needs only p ≠ 0.

**(b) Codex's argument, compared.** Codex's N21b block (lines 884 to 925) and C2 (lines 2786 to 2821): the same textbook equation, Σ_i F_i = −dP_em/dt, and the scope: "The statements give different predictions whenever dP_em/dt ≠ 0 and the indexed momenta are those of the material bodies"; "If the indexed momentum includes the changing electromagnetic contribution, the object being summed is different. O14 does not complete that identification." It also gives the textbook's Newtonian statement with the same mathematics as N21b: internal forces that cancel in pairs give Σ_i F_i = F_ext (Goldstein, Poole and Safko, 3rd ed., §1.2, from memory; Newton's third axiom of motion, *Principia*, 1687). All correct. Two precisions: (i) "|p_in| = E_pulse/c" and C2's "(E_pulse/c)n̂" hold for the plane-wave pulse taken per unit area; for a pulse of finite energy c|p| < U (above). (ii) Codex's deciding observation is a single absorber with the pulse coming from outside; the arrangement of one body is then not closed in the textbook's sense, and the document does not define "closed" (N33b, NOT STATED ON FILE). The two-body form above avoids that question.

**(c) Premise.** P2: *the total momentum that is kept is Σ_i p_i + ε₀∫E × B d³x; the momenta of the bodies alone are not kept while light is between them.* Kind: a result derived from the E-B equations and the force density ρE + J × B, with the momentum of the E-B configuration defined so that the total is kept (Griffiths §8.2, from memory); the textbook supports it by the observed pressure of light.

**(d) Observation.** Momentum taken by a body from light: a hung body that takes in or turns back a pulse (Nichols and Hull, Physical Review 13, 307 (1901); Lebedev, Annalen der Physik 6, 433 (1901); both from memory). The textbook gives Δp = p (complete taking-in); N21b with no member for light gives Δp = 0 for the body (N = 1), or, with the emitter as the second body, the two changes at one moment. **On file: named only.** O-118: "Nichols and Hull 1901: torsion under illumination. Compton 1923: scattered spectral peaks against angle.", "NAMED ONLY (CITED)", "E = hν and p = E/c for one ray (IMPORT)". Read at source on file and nearest: Compton and Simon 1925 (N46b), which registers recoil-electron tracks and the direction of the scattered quantum's secondary track, as an excess over chance, not amounts of momentum; its expected angle is labelled IMPORT by SRO, and SRO reads the events as momentum kept with the light quantum's momentum included. For the two-body form, the deciding observation is the emitter's recoil at a moment before the absorber has taken the pulse in: **not on file.** For the angular form, Beth 1936 is read at source (`READING_beth_1936.md`): the deflection of a hung wave plate under light, "THROUGH A MODEL"; the document states no sum of torques at every moment, so it bears on no item.

**(e) Statement or reading.** N21b's equation is a statement of the document (A3F's formula). That no member of the sum is a pulse of light is a reading: the document leaves it not stated (O3; section 9, item 16). On file outside the document's items, in the ledger: E64 (msg_611), his "yes" to three questions whose second the archive gives as "the premise the proof needs (the bodies hold all the momentum; clocks and rulers hold none)"; it names clocks and rulers, not light. E52 (PR central result 5): "a force that waited for light breaks the conservation of momentum", with "the force on body i from the energy at body j taken at the earlier moment T − d_ij/C, Σ_i F_i(T) is not zero and Σ_i p_i changes". Neither is cited by N21b. Whether either fixes the members of item 4's sum is the author's to say.

**Verdict: CONFIRMED.** Exact on the reading Codex names; precisions in (b).

### 2.4 N1b and N34a

N1b (MODEL PREMISE): "The items that state a conservation hold together: N4a, N17c, N21b with N20a, N30c". N34a: "A3 is taken as given: N1b." Codex's blocks (lines 126 to 158 and 1668 to 1687) set the conjunction against the textbook through N20a and N21b only; N17c is not compared, and N4a and N30c are special cases. Its textbook equations (dE_tot/dt = 0, dP_tot/dt = 0, dQ_tot/dt = 0 for an isolated system; P_tot = Σ_i p_i + ε₀∫E × B d³x) are correct (Griffiths §8.1 and §8.2; Goldstein §1.2; Noether 1918; from memory). Its deciding observation (the momentum a pulse gives to bodies, with the change of the pulse's own momentum) is C2's. Nothing further. N34a is the same item as N1b under another sentence (S34), so its DISAGREES is C1 and C2 for a third time. **Both CONFIRMED.**

### 2.5 C3: the signed baryon number at a collapse

- *The document's side.* N30c (MODEL PREMISE): Cons5 with the readings of electric charge and of the signed baryon number in Conserved: wtotal(q, c) = wtotal(q, b) for every (b, c) with Occurs(b, c), "the outcomes the collapse of b can have" (N30b). Scope: "in every collapse" (S30); the Lean reads it at an input where RollsOccurAt holds (N30e, N30h); "the per-roll formal reading is UNTRACED". Not stated: the readings q_j on E × G/H (N30l), the scope of a face (N30j), the setting Roll (retired, N30k). No item states the baryon number at every moment between collapses.
- *The textbook's side.* Every perturbative interaction of the Standard Model keeps B; the quantum treatment of its SU(2) part changes B and the lepton number L together, ΔB = ΔL = N_g ν with ν a whole number and N_g = 3, so ΔB = 3ν and Δ(B − L) = 0 ('t Hooft, Physical Review Letters 37, 8 (1976); Kuzmin, Rubakov and Shaposhnikov, Physics Letters B 155, 36 (1985); from memory). At low temperature the rate of a ν ≠ 0 change carries the factor exp(−16π²/g²), g the SU(2) constant ('t Hooft 1976, from memory). The values recomputed: ν = −3 to 3 gives ΔB = ΔL = −9, −6, −3, 0, 3, 6, 9 and Δ(B − L) = 0.
- *Codex.* C3 (lines 2823 to 2851): "This is a conditional physical contradiction. N30j–N30l leave the occurrence domain and the reading assignment unspecified." Correct. What decides whether it applies: the textbook's change is one of its time evolution, not of a measurement; it bears on N30c only if such a change is a collapse of item 5 (a pair with Occurs(b, c)). The item speaks only of collapses.
- *Premise.* P5: *B is kept by the classical Standard Model action (a symmetry that follows from its particle content), and changed by the quantum anomaly in steps of 3.* Kind: a result derived from the Standard Model's postulates by its quantum treatment.
- *Observation.* A registered change with ΔB = 3ν ≠ 0, as Codex writes. (A single proton decay, ΔB = −1, is outside both: N30c gives ΔB = 0, and the Standard Model's selection gives only multiples of 3.) The textbook's ΔB = 3ν changes are expected at a rate with the factor above, so the textbook gives none at reach; N30c gives none at a collapse. **On file: named only.** N30n and N47a (OBS O-019, which says that no observed reaction or decay has changed the total baryon number; "LISTED ONLY"); no reading at source. Codex's place for a search, Takenaka et al., Physical Review D 102, 112011 (2020), is not on file.
- *Statement or reading.* N30c is the document's MODEL PREMISE; the identification of the textbook's change with an occurrence is a reading the document does not make.
- **Verdict: CONFIRMED** (as conditional).

### 2.6 C4: what is not a contradiction

The ten entries (N4b, N11d, N12a, N17g, N20c, N21c, N22c to N28c, N30g, N30h, N46a to N46c) were checked against the items: each says exactly what the item does not claim. N20c's entry (an intermediary contribution adds another term) is the same point as C2's two-body form and B9. **CONFIRMED.**

---

## 3. The ten AGREES IN A SPECIAL CASE

| Item | Codex's case (its words, shortened) | Check | Verdict |
|---|---|---|---|
| N4a | "The entries cover the whole isolated system and every contribution is included once. T = t, C = c and E_tot = C²𝓜." | The case is exact: with every energy an entry (light included), the textbook's isolated-system energy is the same at every moment (Noether 1918; Goldstein §2.7; from memory). Not drawn by Codex: N4a with N9a's three kinds (R_i, K_i, U_k, and no entry for light, as N9a defines 𝓔) parts from the textbook in C2's way. Two-body form: between emission and taking-in the textbook gives the bodies' entries a total lower by U_pulse; N4a gives the same total at every moment. Exact difference: −U_pulse against 0. Codex classes N4a as a special case and N21b as a DISAGREES on the same open point (section 9, item 16; O3). | PARTLY |
| N9a | "The system admits the stated decomposition ... The negative binding entry uses the separated-state reference and represents the binding deficit." | K_i = √(m_i²c⁴ + c²p_i²) − m_ic² and E_bound − E_separated = −B are correct. Note: N9a makes the binding entry one of the potential energies U_k; the textbook's deficit is −B = K_internal + U_internal (Codex B10), which for pairs with U ∝ 1/r is U_internal/2 on time average (the virial theorem, from memory). Whether the document's binding entry is U_internal or −B it does not say; with −B and the constituents' K_i both entries, K_internal enters twice, which Codex's "excluding duplicated contributions" covers. | CONFIRMED |
| N14b | the chain rule, ω_T = fω_u; "For finite intervals the exact general statement is ∫ω_T dT = ∫ω_u du"; the product of rates and intervals "holds for constant frequencies". | Correct: with u = τ, dφ/dT = (dφ/du)(du/dT) = fω_u; ω_TΔT = ω_uΔu exactly when the rates are constant over the intervals (recomputed with f = 7/9, ω_u = 5/2, ΔT = 3/4). "E/ω invariant" needs E = ħω in both units, Planck's relation: Codex names it as an input; see list D. Only the algebra is compared. | CONFIRMED |
| N21c | "The particle momentum is differentiable at every moment ... and the force is the total force on that particle." | Correct; the relativistic form F = mγa + (mγ³/c²)(v·a)v rechecked symbolically. The dictionary also needs T an inertial time t and p_i the textbook's momentum, which the document does not state (O14). Codex's note on impulses with jumps is right. | CONFIRMED |
| N22a | odds nonnegative, 0 ≤ g ≤ 1, denominators nonzero; the centre is a centre of energy when its factors are the bodies' energies. | Correct (N22a has signed real odds and any g). Note: the textbook's centre of energy uses total energies (rest and motion); N22a's E_A, E_B are "positive rest energies" (S22, DIFFERENCE) in a toy with "places and odds, and no motion", where the two are one. | CONFIRMED |
| N27a | P₀ ≥ 0, 0 < ρ < 1, amounts fixed, nonzero sum. | Correct. Of these only P₀ ≥ 0 is added; 0 < ρ < 1, AMOUNT-FIXED and 𝓔_a > 0 are N27a's own hypotheses. | CONFIRMED |
| N30a | "A normalized input, a rank-one measurement, and a pass set representing the allowed outcomes." | Correct: a roll has exactly one |c_j|² = 1, so c = e^{iθ}e_j, the textbook's state after a rank-one projective measurement (Nielsen and Chuang §2.2.5, from memory); wtotal(q, b) = b†Qb with Q diagonal. | CONFIRMED |
| N30c | for charge, an input of one charge and measurement maps that commute with the charge; for baryon number, "the B-preserving transitions". | Correct. With RollsOccurAt, N30e gives q_j = wtotal(q, b) on every passing occupied face, so for a normalized input all those faces have one charge: the textbook's charge sectors (Wick, Wightman and Wigner, Physical Review 88, 101 (1952), and Physical Review D 1, 3267 (1970); from memory). Baryon number: C3. | CONFIRMED |
| N32a | "The energy entries are complete for that system and no net energy is transferred across its boundary." | As N4a. | PARTLY |
| N39a | "The system admits the complete energy decomposition in N9a, with each independent interaction contribution included exactly once." | Correct; the dictionary needs C = c (O5: C is a real number, C ≠ 0, among PR's fixed values; the document does not identify it with the speed of light). | CONFIRMED |

---

## 4. List A (mathematics with no textbook counterpart)

Each of the 36 rows (reply lines 2011 to 2048) was checked against its items. Codex itself notes (line 2052) that N4b, N12a, N17g, N20c and N21f have full textbook counterparts in their mathematics and stand in the list for their physical reading.

**CONFIRMED (34 rows):** O2; O6; O9; O13; O15 to O16; the conjunction (N1a, N1b, N7a, N31a, N34a, N43a); the excluded conversion rows (N3a, N4c, N12c, N15a, N17a to N18a); N4a and N32a (closure not stated, N33b); N4b (the item claims no physical freedom: "So the premise lets the values move between entries ... and fixes their sum"); N9a and N39a (the enumeration is N9a's definition of 𝓔; the document itself says that whether light or the internal spaces give an entry is not stated, section 9, item 16, so its completeness is an open point of the document, not a claim); N10c (the factor 2G/c⁴ has its physical place in general relativity: not compared); N11d; N17g; N20a and N42a (with "alone" as the reading of N20b's open contents, and the textbook's static pair forces of 2.1 as particular members of this form); N20c; N21b; N21f; N22a to N23a; N24a; N25a to N26a; N27a to N27d; N27e; N28a; N28b; N28c; N28d; N30a to N30b; N30c; N30d to N30g; N30h; N34b to N37b; N38a; N44a to N45a; N48a. The note under the table on the heading-only items is also right.

**PARTLY (2 rows):**
- **N12a, N40b**, "The unrestricted assignment of arbitrary shares, including signed shares, to arbitrary pieces as a physical description of where energy resides." Right that the textbook has no statement that every signed sharing is a physical one. Not right that the items offer a physical description of where energy sits: N12a states that the total is the same for every sharing; S12's DIFFERENCE says "it does not show that an entry has no place"; N12e and N40a quote "Where the rest-energy equivalent of a potential energy sits: not yet understood". Codex's own C4 line on N12a says the same ("does not assert uniqueness or absence of physical places for energy").
- **N41a, N41b**, "The particular combination of a change of the document's objects at the same T and the as-yet-unspecified registration formula." Both items are NOT STATED ON FILE: they hold no mathematics, so there is no mathematics to lack a counterpart. And a change at one moment at separated places has textbook counterparts: Codex's own B8 first case (Newtonian pair forces at the same t) and the textbook's projection of a joint state of two separated parts, which changes the conditional state of the far part at once while its reduced state ρ_B is unchanged (Nielsen and Chuang §2.4 and §2.6, from memory; Codex's N41a block gives the ρ_B statement).

---

## 5. List B (textbook mathematics the document does not have)

Each entry was checked; all 20 are correct and are textbook statements the document does not hold. **All CONFIRMED.** Points checked in detail:
- B1: d/dt ∫_V ρ_A = −∮ j_A·n dA + ∫_V s_A; correct; the document has totals and item 3's product, and no equation place by place ("no entry is given a place", S12).
- B2: dE_L/dt = −∂L/∂t from Lagrange's equations; correct (Goldstein §2.7, from memory).
- B3: ∂u/∂t + ∇·S = −J·E (Poynting); correct (Griffiths §8.1).
- B4: P_em = ε₀∫E × B = (1/c²)∫S, using ε₀μ₀c² = 1 (checked); correct.
- B5: Maxwell's stress tensor σ_ij and f_i = Σ_j ∂_jσ_ij − ∂_t g_i; correct (Griffiths §8.2.2).
- B6: continuity from the divergence of the Ampère–Maxwell equation; correct.
- B7: B = (1/3)(N_q − N_q̄); the anomaly ΔB = ΔL = 3ν; correct (convention factors from memory).
- B8: the three cases (Newtonian pair forces at one t; the retarded solutions; an equal-time first-order system with a finite speed, the wave equation written as ∂_t u = v, ∂_t v = c²∇²u); correct, and the distinction it draws is the one 2.1 and 2.2 rest on.
- B9: the third term for what the textbook places in light between the two changes, Y_A + Y_B + Y_transit constant; exact.
- B10: the table of potential energies; correct; its remarks on one interaction entering twice bear on N9a (section 3).
- B11: a constant added to a potential energy changes no force; correct.
- B12: E = γmc², p = γmv, E² = c²|p|² + m²c⁴, E = c|p| for a massless particle, M_inv = E_tot/c² exactly in the frame with P_tot = 0, and the two limits; correct.
- B13: canonical momentum γmv + qA against the momentum of motion γmv; correct.
- B14: d/dt(E X_E) = ∫ j_E d³x (integration by parts, surface terms zero), and = c²P where j_E = c²g; correct.
- B15: the dimensions of the document's M(O) (energy × length²) and of angular momentum (energy × time); correct.
- B16: d⟨Q⟩/dt = (i/ħ)⟨[H, Q]⟩ + ⟨∂Q/∂t⟩; the sign rechecked, (1/(iħ))[Q, H] = (i/ħ)[H, Q].
- B17: keeping the mean for every input is Σ_j M_j†QM_j = Q; keeping each outcome is stronger; correct.
- B18, B19, B20: correct.

**Two textbook statements on these points that list B does not give** (from memory): (1) the textbook's static pair forces as functions of the places and the pair potential energies, F_i = Σ_j U_ij (x_i − x_j)/|x_i − x_j|² for U ∝ 1/r (2.1); (2) the bound c|P_em| ≤ U_em for every configuration of E and B, with equality only for the plane-wave idealization (2.3).

---

## 6. List D (textbook mathematics used without saying so)

For each row, the sentence of the document that uses it:

| Row | Textbook statement | Used under | Verdict |
|---|---|---|---|
| O1 | events ℝ × ℝ³, s = ct | section 0, O1 (GEO N1a, GEO N4a) | CONFIRMED |
| O2 | the group SU(2) × SU(3) × U(1) | section 0, O2 (GEO section 0; msg_2159) | CONFIRMED |
| O3, N19a | bodies numbered 1 to N | O3; S19 | CONFIRMED |
| O4, N9a | E_tot = Σ_iR_i + Σ_iK_i + Σ_kU_k | S9 and S11 (A3F item 1) | CONFIRMED |
| O5, O12, N2a, N11a, N11b, N39a | an amount of energy over c² | S2, S11, S39 ("mass equivalent", his words), with C in the place of c (O5 does not identify them) | CONFIRMED |
| N9a | the binding negative, from the separated parts | S9 and S11 ("its entry negative") | CONFIRMED |
| O6 | the work ∫F·dr | O6 (PR line 40, A1's footnote) | CONFIRMED |
| O14, N19a | P = Σ_ip_i | S19 | CONFIRMED |
| O14 | p = Ev/c² for a free body | O14, quoting MG line 66 ("Π = Σ_a 𝓔_a v_a / C²"), which MG labels "DEFINITION to state; UNTRACED" | CONFIRMED |
| N21d to N21e | Ṗ = Σ_iF_i | S21 | PARTLY: the import is named: N21c is "taken from textbook physics, and marked so on file" (PR line 59, "IMPORT"); Codex's note under its table says so |
| N21g | the derivative along a common shift | S21 (`forces_sum_zero`) | PARTLY: the step to a force is labelled "IMPORT, msg_925" in the item; the shift derivative itself is mathematics |
| O15, N30a | Σ_jq_j\|b_j\|² = b†Qb, the mean of a reading | S30 (`wtotal`; REF labels its form HINT and UNTRACED, as O15 quotes it) | CONFIRMED |
| O17, N22a, N27a | the centre of energy Σ_aE_ax_a/Σ_aE_a | S22, S27 | CONFIRMED |
| N22a, N27a | P₁ = P₀g/ΣP₀g, conditioning | S22, S27 | CONFIRMED |
| N37a | the odds add to one | S37 (CM N1c) | CONFIRMED |
| N6a, N30c | additive signed readings of charge and baryon number | S6, S30 | CONFIRMED |
| D2, 19 rows | finite sums, the mean value theorem, signed measures, the chain rule, linear maps, wedge products, conditional means | the items named; their proofs are printed in the document, and some name their source (Mathlib's `hasSum_of_disjoint_iUnion` in N12b; "the mean value theorem" in N21d; "the shoelace formula" in N28b) | CONFIRMED |
| D3 | the five premises whose source is not the textbook | N17c, N20a, N21b, N28a's conditions, N30c | CONFIRMED |

**Addition, not in list D:** N14b's "E/ω invariant" (OC, as REF COL-011 quotes it) holds only with E = ħω in both units, Planck's relation (Planck 1900; Einstein 1905; from memory), which N14b does not name. The document names Planck's relation only where it quotes A4's row (section 10.3, place 7). Codex's N14b block names it as "a separate physical input".

---

## 7. A sample of the AGREES

Taken as every third AGREES in the reply's order, starting from the first (20 items), and the one AGREES on a MODEL PREMISE, N33a. Each was worked from the item first.

| Item | Check | Verdict |
|---|---|---|
| N2a | 𝓜 = E_tot/c² with C = c; Codex notes the invariant mass differs. | CONFIRMED |
| N9b | the size of a union of three disjoint sets. | CONFIRMED |
| N10c | distributivity of 2G/c⁴ over three terms; the physical place of 2G/c² is in general relativity: not compared. | CONFIRMED |
| N11b | the total of a finite signed measure. | CONFIRMED |
| N12a | 1ᵀSᵀv = (S1)ᵀv = 1ᵀv; 100 random signed share tables, exact. | CONFIRMED |
| N14a | a reading as a number in a unit; only the algebra compared. | CONFIRMED |
| N15c | ax = by, a ≠ 0, gives x = (b/a)y; b = 0 gives x = 0. | CONFIRMED |
| N17d | ab = K ≠ 0 gives a ≠ 0, b ≠ 0. | CONFIRMED |
| N17g | injective exactly when every preimage has at most one point; the example (a − a₀)²ℓ has the preimage {a₀} of 0 and equal values at a₀ ± 1. | CONFIRMED |
| N20c | the two jumps cancel at every T exactly when T₁ = T₂ ([T ≥ T₁] is the step continuous from the right). No difference hides in the algebra; its use for "changes are at once" rests on there being no third term, which is where B9 and C2 come in. | CONFIRMED |
| N21e | a constant P gives Σ_iF_i = 0 where F_i = p_i′. | CONFIRMED |
| N22b | the removed and kept parts of a mean; 60 random cases, exact. | CONFIRMED |
| N27b | the same for N bodies and any joint odds; 60 random cases, exact. | CONFIRMED |
| N28a | M(O) = 0 for every O exactly when X_R = X₀ and S = 0 (d ≥ 2); the moment formula of N27c rechecked in 60 random cases. N28b rechecked: N = 3, α = 1/3, triangle (0, 0), (4, 0), (1, 3): β = 1/9, M(O) = 8/3 = (2/9) × 12; N = 4, quadrilateral (0, 0), (2, 0), (3, 2), (0, 1): β = 1/17, M(O) = 98/51 = (14/51) × 7; in both the centre is kept. | CONFIRMED |
| N30f | a whole input on one face; the reading is that face's. | CONFIRMED |
| N30m | the Borexino bound as quoted. Codex gives the report and not the textbook's expectation for the channel: the textbook's kept charge forbids e → γν, so it gives no signal, as the bound has; this decides nothing. | CONFIRMED |
| N34b | both directions of the independence, from N30f and N30g. | CONFIRMED |
| N37a | the odds add to one. | CONFIRMED |
| N46a | Hofstadter and McIntyre 1950: 89 events within ±1.5 × 10⁻⁸ s, as the document quotes SRO. | CONFIRMED |
| N47a | no confirmed ΔB ≠ 0; the document's source is named only. | CONFIRMED |
| N33a (MODEL PREMISE) | Codex: dE_tot/dt = 0 gives E_tot(t₁) = E_tot(t₂) "for the complete energetically isolated system", with E_tot = C²𝓜; it notes that "closed" is not defined (N33b). The agreement is exact for the textbook's classical isolated system with T an inertial time. The dictionary leaves out which textbook quantity 𝓜(T), one real number at every T, is in the textbook's quantum theory: the energy of a state of one total energy (then the agreement is exact), or the mean ⟨H⟩ (kept by the system's own evolution, B16, while B17's difference between keeping a mean and keeping each outcome applies; the textbook keeps each outcome's energy at a projection only when the projection commutes with the energy). Codex draws this distinction for charge and baryon number at N30c, not for energy here. | PARTLY |

---

## 8. Additions not in Codex's reply

1. **The retarded form of N42a** (2.2): on the reading in which Z(T) holds the bodies' places and amounts that are functions of those places, and no E-B configuration, two pasts with one Z(T) give two textbook forces (ratio 100/81 in the example). Deciding observation: a change at a separated body within the light time; not on file.
2. **The two-body form of C2** (2.3): emitter and absorber, nothing else: textbook P_bodies(T) = −p between the two changes; N21b with no member for light gives 0 at every T. Not on file.
3. **N4a with N9a's three kinds** (section 3): the energy form of 2: −U_pulse against 0. Not on file.
4. **Planck's relation in N14b** (section 6).
5. **The textbook's static pair forces** as functions of places and pair potential energies, and the bound c|P| ≤ U (section 5).

---

## 9. For the lead

1. **Every confirmed difference except C3 turns on one point that the document leaves not stated:** whether light (the textbook's E-B configuration) is an entry of item 1 and a member of item 4's sum, and what Z(T) holds (section 9, item 16; N20b; O3). C1 is a difference only on the reading in which Z(T) holds no direction; C2 and its energy form (N4a with N9a) only on the reading in which no member is light; N42a's retarded form only on the reading in which Z(T) holds the bodies alone; and the use of N20c for "changes are at once" rests on there being no third term between the two changes (Codex B9 and C4). On file outside the items: ledger E64 (msg_611, the bodies holding all the momentum, clocks and rulers none; light not named) and E52 (PR central result 5, a force that waits for light breaking the keeping of momentum). This is the author's to say; nothing here resolves it.
2. **C3 is conditional:** it applies only if the textbook's ΔB = 3ν change is a collapse of item 5; the document states nothing on the baryon number between collapses.
3. **Codex's classes are uneven:** N4a and N32a are AGREES IN A SPECIAL CASE ("the entries cover the whole isolated system"), N21b is DISAGREES ("the indexed momenta are those of the material bodies"), on the same open point. The five DISAGREES are C1 and C2 under five item names.
4. **Two precisions on Codex's exact claims:** the equal energy density in C1 is exact for a charge spread over a region (for a point charge, only for the other sources' part); "|p| = E/c" in C2 is exact for the plane-wave pulse per unit area (for a finite pulse c|p| < U). Neither changes a difference.

*Written by Claude.*
