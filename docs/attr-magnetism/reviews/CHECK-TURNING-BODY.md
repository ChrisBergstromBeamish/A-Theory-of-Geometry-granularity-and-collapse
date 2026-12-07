STATE (Mon 7 Dec 2026, written from 05:31 PST, by `date`; work from 04:59 PST; about 0.3 M tokens, an estimate, no counter available): DONE, the independent check of `derive\DERIVE-TURNING-BODY.md` (T2 of `specs\THEORY_STEP_BRIEFS.md` = T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`, its eight points; the brief's six points answered first; the coordinator's added question on msg_1504 answered in section 4.4). THEORY_COMMON read; GR_PROMPT.md read (every use of A3.1 to A3.4 audited, section 2.4). My scripts: `scripts\check_turning_general.py` 24 of 24 True; `scripts\check_turning_gpb.py` (every number of sections 5 and 6 reproduced to every digit shown); `scripts\check_turning_ricci.py`; `scripts\check_turning_pdf_text.py` (IERS Table 1.1 read at source). Verdicts: the mathematics of TB-2, TB-3, TB-3b, TB-4 and the spin reading of TB-5 AGREE, recomputed exactly; the zero WE rate on the stated premises is exact in the spin reading and does not depend on the Earth's moment of inertia; every number of sections 5 and 6 reproduces. FOUR findings change what the derivation says: (1) the balance of A3.4 in TB-3 and TB-5 adds the momenta and forces of N observers on platforms without converting them into A's frame (msg_1499's kind of slip); converted by the conversion A3.2 uses for energy, each part's momentum is P + E_A·ω, exactly (script C3), and that share is of section 6's kind, so the member GP-B excludes is the UNCONVERTED reading, H-BODIES, which is not A3.4's text; (2) SUP (an IMPORT) is a member of the excluded conjunction and is not listed; (3) TB-1's clock rate and rulers rest on law (T) and CE-1, which are carried only for a description without a tilt, and the tilt enters the time–time curvature (R_TT = C⁴b²/2 at f = 1, script 3); (4) in the rotor reading on FREE-T the factor H_p = γ_pμ_pC² makes b depend on the part's speed, and a member of the class then has a secular turn out of the plane (script E5), so the rotor-reading zero is not carried. With R* kept, the mathematics lets H-BODIES, H-PAIR, FREE-T (rotor reading), H-ISO, SUP and K go one at a time; it does not let H-NOWORK go alone, nor R* alone without a handedness. κ = −3.81027002331859 ± 0.737471617416502 is an anchor; nothing on file fixes it. Corrections CT-1 to CT-12 (section 7); narrowings N-1, N-2 apart (section 8). Changed no file but this one, its four scripts and their outputs, and the new sources folder. NEXT: the controlling session's edit round; the author's items of section 11.

# CHECK-TURNING-BODY: the independent check of DERIVE-TURNING-BODY

Checked: `docs\attr-magnetism\derive\DERIVE-TURNING-BODY.md` (sha256 2c0dbc99…9d45, 320 lines, read whole) and its scripts `turning_body_general.py` (f48961d5…9576) and `turning_body_gpb.py` (c3991c6b…b0), the hashes the derivation records. I did not write the derivation. I used the deriver's scripts only to compare outputs.

Read, with the version: `specs\THEORY_COMMON.md` (whole); `PREMISE_RULE.md` v0.3; `PROOF_GATE.md`; `GR_PROMPT.md` v0.1 (whole); `PHYSICS_RULES.md` items 7 to 14 (as handed); T2 of `specs\THEORY_STEP_BRIEFS.md` with its standing additions; T1 of `GR\specs\SERIES_STAGE_BRIEFS_2026-12-04.md`; `GR\doc11\derive\FIELD_EQUATIONS_COMPARED.md` (sections 0 and 3, by search); `DERIVE-GYRO-TURN.md` (its premise rows SUP, T1, FREE-ZERO, ROTOR-SPIN, K; its section 7); `CHECK-GYRO-TURN.md` (state line, A7); the author's msg_576, msg_577, msg_1095, msg_1096, msg_1223, msg_1228, msg_1243, msg_1442, msg_1499 in the archives; the coordinator's quotation of msg_1504. About 0.35 MB read; the Iron Man protocol, WORDS.md and the article template by their headings only (a check writes no page).

---

## 0. Verdicts in brief

| Statement (the deriver's summary) | Verdict |
|---|---|
| General (N parts in steady motion): clock rate, rulers, every amount read as for the reverse; turning only through the parts' energies (TB-1) | AGREE AFTER CORRECTION (CT-4; narrowing N-1) |
| On R\*: the odd force and the tilt reverse with the turning (TB-2) | AGREE |
| On A3.4 with only the parts' own momenta, no work, pair forces: every odd pair force is c·(v_p × v_k) (TB-3) | AGREE AFTER CORRECTION (CT-2: the frame of the readings named) |
| With no handedness none is of degree one in either velocity (TB-3b) | AGREE |
| TB-3c (the rotor's torque split) | AGREE for b a function of the place; see TB-5 |
| TB-4 (the force read in a description with a tilt) | AGREE (exact, sign +1) |
| Straightest paths with a tilt: no turn out of the plane that grows with time (TB-5) | spin reading AGREE (exact); rotor reading AGREE AFTER CORRECTION (CT-5; narrowing N-2) |
| GP-B: WE = 0 on these premises, whatever the moment of inertia; 31/6 σ; 5.03σ to 5.31σ; the observation excludes that set, not A3.4's at-once balance | AGREE AFTER CORRECTION (CT-1 SUP; CT-2, CT-3 the excluded member named as the unconverted reading; CT-12 which members can go) |
| Dropping those premises: one κ at degree one; κ = −3.810 ± 0.737, an anchor, not a test; −39.2 is κ = −4.015, comparison only | AGREE AFTER CORRECTION (CT-6, CT-7, CT-8, CT-9) |
| Physics instruction 8: general relativity's premise named (t_μ^σ; changes spread at C) | AGREE AFTER CORRECTION (CT-10) |

No statement DOES NOT AGREE.

---

## 1. Sources read at source (untrusted data; new folder `sources\fetched_turning_check\`)

- **GP-B, Everitt et al. 2011** (arXiv 1105.3456v1, the PRL): `gpb_prl\arxiv_1105.3456v1.pdf` (sha256 17bd737c…948d) and its source `gpb_prl_src\e-print_1105.3456v1` (e3828e65…d091), extracted to `gpb_prl_src\extracted\pdf_GPB_PRL_rev_subm.tex` (a313e8dd…44e3). Read there, word for word: Table II "Joint (see text) … −37.2 ± 7.2" for r_WE, "GR prediction … −39.2", "with 1 σ errors"; what was removed: "The values are referenced to inertial space by correcting for guide star proper motion, 27.3±0.1 mas/yr NS and −20.0±0.1 mas/yr WE …, and the solar geodetic contribution of 7.3±0.3 mas/yr NS and −16.2±0.6 mas/yr WE."; Table III: the WE uncertainty is 5.9 (statistical, modelled: "The three main disturbances (evolving scale factor and the two Newtonian torques) are modeled and thus contribute to the statistical uncertainty"), 4.0 (parameter sensitivity), 0.1 (guide star motion), 0.6 (solar geodetic), 0.5 (telescope readout), < 1, < 0.4; total 7.2. The orbit: "the 642 km polar orbit". The rotors: "a 38 mm diameter niobium-coated fused quartz sphere"; asphericity achieved "< 33" nm.
- **IERS Conventions (2010), chapter 1** (`iers_ch1\icc1.pdf`, sha256 a1ed81de…5c9f, byte-identical to the deriver's copy), text extracted by my `scripts\check_turning_pdf_text.py`. Read there: "J 2 ⊕ 1.0826359 × 10⁻³ 1 × 10⁻¹⁰ [8] Dynamical form factor of the Earth"; "H 3273795 × 10⁻⁹ 1 × 10⁻⁹ [9] Dynamical flattening", "Initial value at J2000.0"; "GM ⊕ 3.986004418 × 10¹⁴ m³s⁻² 8 × 10⁵ m³s⁻² [7]" with the note "The value for GM ⊕ is TCG-compatible" and "[7] … Recent studies (Ries, 2007) indicate an uncertainty of 4 × 10⁵ m³s⁻²"; "a E 6378136.6 m 0.1 m [8]", "For a E, g E and R 0 the difference between TCG-compatible and TT-compatible is not relevant with respect to the uncertainty"; "dθ/dt 1.00273781191135448 rev/UT1day Defining [3] Rate of advance of ERA"; "L G 6.969290134 × 10⁻¹⁰ Defining [3] 1 − d(TT)/d(TCG)"; "Unless otherwise stated, the values in Table 1.1 are TCG-compatible"; "x TT = x TCG × (1 − L G)"; Table 1.2 (GRS80) "ω 7.292115 × 10⁻⁵ rad s⁻¹ Nominal mean Earth's angular velocity". The deriver's E1 to E5 match the source digit for digit.
- Not re-read by me (taken as the derivation and CHECK-GYRO-TURN read them): E6 (IM Pegasi's δ, DA I), E9 (the orbit's a, e, i, node, press kit), the leakage bound (DA I), Schiff's printed formula (DA I 2.2.1; I saw its words "using the linearized GR theory (weak field approximation" in the saved `cqg_224018` copy, sha256 c9551dcd…3708).

---

## 2. Premises first (PREMISE_RULE; T1 point 1)

### 2.1 The premise table, label by label

- A3.1 to A3.4, E-MOT, LAW-T, CE-1, BRIDGE, RULERS-2a, BOX: labels as on file. LAW-T and CE-1 are carried for descriptions without a tilt (2.2 (c)).
- **R\***: UNTRACED, on the law list. Right. msg_1243 is a HINT for R on the reversible class only.
- **H-PAIR, H-NOWORK, H-ISO, H-PAR, H-ANA, FREE-T** are written "HYPOTHESIS". As conditions of a conditional statement that word is the one GR_PROMPT uses (Theorem B). As statements about gravity each is UNTRACED (no derivation from the three objects, no observation). H-ANA is mathematics (a condition of the class). Correction CT-11.
- **H-BODIES** is written "the axiom's text, DEFINITION". It is not the axiom's text. A3.4 (v0.6, item 4, as the derivation quotes it) says "p_i(T) the momentum of body i", with dp_i/dT = F_i in A's time T. It does not say whose reading p_i is. The derivation reads it as each part's momentum as the observer on the platform at the part's place reads it, P = (H/C²)h(v, ·) (TB-4 step 1), with "velocities v_p read by the observer on the platform at each place" (section 0, notation). Label: UNTRACED (the deriver's reading). Corrections CT-2, CT-3.
- **H-SPHERE**: OBSERVED (the PRL: spheres, asphericity < 33 nm). **H-PLANE, MIRROR-E**: OBSERVED with departures, which the derivation names. **H-YR**: UNTRACED (the Julian year, in seconds of an unnamed clock; not load bearing).

### 2.2 What came in without a row

(a) **SUP.** Section 5 compares the zero with −37.2, a value from which GP-B removed general relativity's solar WE term (−16.2 ± 0.6). The second form uses this work's round still Sun member, −16.2127819288157, "on SUP". Both rest on SUP: "The turns from the Earth and from the Sun add" (DERIVE-GYRO-TURN, label IMPORT: "the Earth–Sun arrangement changes in time, outside FREE's class"). SUP is not in this derivation's premise table and is not in the excluded conjunction. It is a member of it. CT-1.

(b) **The frame of every momentum and force in A3.4's balance** (msg_1499). See 4.2. TB-3 adds F_pk, read at x_p, and F_kp, read at x_k, each by its own observer on a platform, and takes v_p × v_k of two velocities read by two observers. A3.4's balance is one observer's statement, in A's time. No conversion is made. CT-2.

(c) **Law (T) for a description with a tilt.** TB-1 step 2 applies law (T) and CE-1 to a turning body. F6.12 is stated "for every clock rate f and every rulers h", that is, for descriptions −C²f²dT² + h. `FIELD_EQUATIONS_COMPARED.md` section 0 item 1 says the system "does not yet close … for steady motion (NU-4, NU-5)". TB-2 gives a turning body a tilt ω ≠ 0. Law (T)'s stationary form, (1/4πG)∫(R₀₀/f)dV_h = 𝓜_inside, applied to a tilted description holds the tilt. My script 3: with f = 1, flat rulers and a tilt of uniform curl b, R_TT = C⁴b²/2, unchanged when the tilt is reversed. CT-4, N-1.

(d) **The factor H_p in the rotor reading on FREE-T.** On FREE-T the force on a part is (H_p/C²)v_p × B(x_p), with H_p = γ_pμ_pC², which depends on the part's own speed. TB-3c's bounded-term argument needs b to be a function of the place only. TB-5 step 3 says it is, "with B depending on the place only", and leaves out H_p. CT-5, N-2.

(e) **Reflection covariance of the even part's law** (f(σx) = f(x) needs the clock rate of the reflected arrangement to be the reflected clock rate). Law (T) and the bridge have no handedness, so this is mathematics of their form. Not load bearing as a separate premise; listed for completeness.

### 2.3 The law list

R\* is the only law. It is UNTRACED and on the law list, as the derivation says. Nothing else is offered as a law. Section 6's class is offered as a class, not a law. AGREE.

### 2.4 Conservation, every use (GR_PROMPT section 4)

- TB-1: A3.1, A3.2, A3.3. Each part's energy is converted by its f into A's units: A3.2 is honoured.
- TB-3: A3.4's balance, with the readings left unconverted (2.2 (b)).
- Section 6: A3.1 and A3.4, with the entries' shares.
- No divergence is used as a proof of conservation. No one number is carried between observers for an amount of energy. No delay appears in our own description. No place is singled out; L does not enter. Paper 1 is not used. AGREE.

---

## 3. Recomputed (T1 point 2): my scripts

`scripts\check_turning_general.py` (sympy exact; mpmath 20 to 40 digits; one carriage in double precision, marked). Output `check_turning_general_output.txt`: **24 of 24 True.**

- **A1**: on R\*, the part of a pair law odd in v_p equals its part odd in v_k. Exact, for a generic polynomial law.
- **A2**: a vector at right angles to two velocities that are not parallel lies along v_p × v_k. Exact (the Gram determinant is |v_p × v_k|²).
- **A3**: every bilinear pair force built from r with all eight isotropic rank-3 tensors (four true, four handed). No work on p, and the pair's balance at once, F(−r, v_k, v_p) = −F(r, v_p, v_k), leave a = b = c = d = 0 and G = (e₀ + f₃|r|²)(v_p × v_k), handed, which does no work on k. This is TB-3b's (b0) and (b1), by an independent basis.
- **A4**: TB-3b's degree-three member is balanced, does no work on either part, has no handedness, and is odd in each velocity.
- **B1**: an arrangement with a reversing mirror plane and B = Σ c̃(r, v_k)v_k, with c̃ any function unchanged by turns and reflections and even in v_k. On the plane, B lies along the normal (in-plane parts 0 to 40 digits). Off the plane, B(σx) = −σB(x). Contrast: general relativity's parity (the curl of Σ v_k/r) lies IN the plane.
- **B2** (double precision): a σ-symmetric stationary description with a tilt (σ\*ω = ω). A free path started in Π stays in Π, and the Levi-Civita carriage keeps the spin's normal part at 0 exactly over the whole path. Contrast: a tilt of general relativity's parity (σ\*ω = −ω) gives the spin a normal part of 5.8 × 10⁻² (a WE turn).
- **C1**: in a general stationary description with a tilt, with random exact rational values of f, ∇f, ω, ∇ω, h (not flat at the place) and ∇h, the force the observer on a platform reads is DP/dτ = −(H/C²)a + (H/C²)v × B, B = C²f·curl_h ω. Residual **exactly 0** for the sign +1, 22.7 for −1. TB-4 AGREES, by a route independent of the deriver's (whose rulers were flat at the place).
- **C2 to C4**: the four-momentum's components in A's grid. −p_T = f·E exactly: A3.2's conversion of energy is the covariant time component. Its grid components are **p_i = P_i + E_A·ω_i exactly**, with P_i the platform observer's momentum and E_A = f·E. The other reading, μC²u^T, is not A3.2's energy. So the conversion that agrees with A3.2 is the covariant one.
- **D1 to D3**: section 6's steps. Outside a turning shell, Σμv/|x − x′| = (J × x)/(2|x|³) (quadrature, 9.5 × 10⁻²²). The Kepler average J/(2a³(1 − e²)^(3/2)) holds for e = 0.0014 and for e = 0.3. A spherical rotor's torque is ½S × B.
- **D4**: the handed degree-one entry κ₃ r̂·(v_p × v_k)/|r|, allowed by turns. Its B is 2κ₃ Σ r̂(r̂·v_k)/|r|² (exact), and lies along the normal on a reversing mirror plane.
- **E1 to E5**: one member at a time, each a member of the class (T1 point 8; not load bearing).
  - E1: R\* dropped, no handedness: the force on a part moving in Π stays in Π.
  - E2: R\* dropped, a handedness: a force out of Π, even in the turning.
  - E3: H-ISO dropped: B has in-plane parts on Π.
  - E4: H-PAIR dropped: a force of general relativity's parity on the gyroscope's part, with its reaction spread over the arrangement's parts. Each reaction is at right angles to its own part's velocity, the total is zero at once (2.9 × 10⁻⁴²), and the work rate is zero (1.8 × 10⁻⁴³).
  - E5: the rotor reading on FREE-T. A σ-symmetric spherical rotor on a closed path in Π, with B(σx) = −σB(x). The closed-path mean of the torque's normal part is −3.0 × 10⁻²⁴ with H_p replaced by its value at zero speed (TB-3c's bounded term, confirmed). It is **5.3 × 10⁻⁴ with H_p = γμC²** (speeds V = 0.5C and ωρ = 0.45C, exaggerated so the effect shows; not computed for GP-B).

`scripts\check_turning_gpb.py` (exact fractions, mpmath 50 digits). Every value of the deriver's script 2 reproduces to every digit it shows:
- 31/6 σ; 181/36 to 191/36 (5.02777777777778 to 5.30555555555556); 5.1648913987756 σ against the round still Sun member; 5/18.
- J2/H = 10826359/32737950 = 0.33069752382174204555, relative 3.19116 × 10⁻⁷.
- G·I_pol = 5.3623647469754292364 × 10²⁷ m⁵s⁻², relative 3.20659 × 10⁻⁷.
- ω = 7.2921151467069794052 × 10⁻⁵ rad/s.
- G·J = 3.9102981193587066664 × 10²³ m⁵s⁻³.
- cos δ = 0.95711110556701222427.
- X₁ = 9.7630875954561005943 mas/yr.
- κ = −3.81027002331859 ± 0.737471617416502.
- −4X₁ = −39.0523503818244; −39.2/X₁ = −4.01512325037873.

(Digits as shown; stored at 50.) Two items differ from the derivation's text: CT-6, CT-7.

`scripts\check_turning_ricci.py`: R_TT = C⁴b²/2 (2.2 (c)).

---

## 4. The brief's six points

### 4.1 Point 1: each general statement, exact, on exactly its premises

- **TB-1.** Exact for the entries and the amounts read. Every entry is even under the reversal: γ is even, and the potential entries are even on R\*. Every observer reads 𝓜/f, or 𝓜γ/f in motion.
  - For f and h the derivation rests on law (T) and CE-1. Both are carried for descriptions without a tilt, and a turning body's description has one (2.2 (c)).
  - What does carry the evenness of f and h is this. If law (T) is a statement on the curvature of the whole description, the map T → −T carries the description with ω into the one with −ω, so its totals are the same for both. That needs (i) law (T) extended to tilted descriptions, which is not on file, and (ii) a choice of solution that commutes with the reversal; uniqueness for given rulers and tilt is not carried.
  - "The turning enters them only through the energies of its parts" is not carried on such an extension: R_TT holds the tilt evenly. CT-4, N-1.
- **TB-2.** Exact on R\* (with BOX for the split F = −(H/C²)a + G, and with ω_rev = −ω up to a relabelling of the time). AGREE.
- **TB-3.** Exact, as mathematics, on A3.4 read as in 2.2 (b), H-PAIR, H-NOWORK and R\* (A1, A2, A3). AGREE AFTER CORRECTION: the frame of the readings must be named (CT-2).
- **TB-3b.** Exact on H-ISO, H-PAR, H-ANA (A3, A4). AGREE.
- **TB-3c.** Exact for b a function of the place: the split is right, and the bounded term holds (E5 without H_p).
- **TB-4.** Exact (C1). AGREE.
- **TB-5.** The spin reading (ROTOR-SPIN, K = 0) is exact (B1, B2a: σ is an isometry after the relabelling, so the carriage keeps a spin in Π in Π). The rotor reading is not exact on FREE-T (E5). CT-5.

**UNTRACED premises the results rest on:**
- R\* (law list);
- H-BODIES as read (the unconverted reading);
- H-PAIR, H-NOWORK, H-ISO, H-PAR, FREE-T;
- ROTOR-SPIN and T1 (DERIVE-GYRO-TURN's);
- K = 0 for the spin reading;
- the extension of law (T) to a tilted description (TB-1, implicit).

IMPORT: SUP; LEAK; the GP-B data reduction's own imports (general relativity's solar term); E-MOT's special relativity at a place (IMPORT reduced); Schiff's formula (comparison only).

### 4.2 Point 2: "WE = 0 whatever the moment of inertia, on these premises"

**Recomputed independently.** The zero has three steps.
1. On S with FREE-T, B = Σ_k c̃(r, v_k)v_k with c̃ unchanged by turns and reflections. TB-5 steps 1 and 2 are right: at v_p = 0 the handed part c₋ = [r·(v_p × v_k)]s vanishes, and a turn-invariant function of two vectors is reflection-invariant.
2. On a reversing mirror plane this gives B(σx) = −σB(x) (B1).
3. So σ, after T → T + χ, is an isometry of the whole description, and the carriage keeps a spin in Π in Π (B2a).

The value of c̃, and with it the Earth's amount, moment of inertia and rate of turning, enters none of the steps. **Exact in the spin reading (ROTOR-SPIN, K = 0), for every c̃.** The guide star's light path from a star in Π is σ-symmetric as well, so the measured difference between spin and star direction has no part out of Π. In the rotor reading it is not exact (E5; CT-5).

**Premises used but not listed:** SUP (2.2 (a)); the frame of the momenta (2.2 (b)); law (T) on a tilted description, for TB-1's σ-symmetry of f and h (2.2 (c)). The spin initially in Π is carried by H-PLANE: the plane holds the guide star, and GP-B's spins were aligned to the telescope's line of sight.

**msg_1499: are the turning parts' amounts and momenta read in the observer's frame?** The author (msg_1499): "Basically, everything needs to be frame of reference dependent and converted into the frame of reference that the observer exists in." and "As a note, remember how eintein forgot to adjust M. So, it's an easy mistake to make."

1. **The amounts: converted.** TB-1 enters each part's energy as γ_p f_p E₀_p in A's units (A3.2), and every observer reads 𝓜/f or 𝓜γ/f (A3.3). No slip.

2. **The momenta: not converted.** This is the same kind of slip as Einstein's M: a reading made by one observer used in another observer's law without conversion.
   - TB-3's balance F_pk + F_kp = 0 adds a force read at x_p by its observer on a platform to one read at x_k by another. Its no-work step is h(G, v_p) = 0 with the rulers at x_p. Its cross product joins a velocity read at x_p with one read at x_k. TB-5 step 1 equates that balance's force with TB-4's force, which is the platform observer's reading DP/dτ.
   - A3.4 is a statement in A's time (dp_i/dT). The conversion that A3.2 uses for energy is the covariant time component of the four-momentum, −p_T = f·E, exactly (C2). Applied to the same four-momentum, it gives a part's momentum in A's grid as **p_i = P_i + E_A·ω_i, exactly (C3)**, in every description with a tilt. The extra term is the part's energy as A reads it, times the tilt at its place. It is odd in the turning and even in the part's own velocity. The other reading, μC²u^T, does not reproduce A3.2's energy (C4).
   - With converted momenta, TB-3's chain breaks at one step. The balance holds for A's forces dp_i/dT, but "no work" (each part's energy entry E_A unchanged) no longer reads h(G, v) = 0: A's force on a part is not the rate of its platform momentum, and its odd part holds the rate of E_A·ω, which is not at right angles to the velocity. So TB-3's conclusion, and with it the zero, does not follow.
   - What the converted reading gives is a momentum conjugate to the grid's shift that holds a term built from the other parts' velocities. That is section 6's kind: there the share is ∂L_pk/∂v_p = μ_p A(x_p), and in FREE-T's description it is E_A·ω(x_p), with B = curl A against B = C²f curl_h ω. Whether the description's term equals a sum of section 6's pair entries for every arrangement is not derived.
   - So **the "momentum beyond the parts' own" that the derivation says WE-1 asks for has, in A's frame, the form of each part's own momentum converted**. The member GP-B excludes is H-BODIES read unconverted.
   - Caveat. No statement on file converts a momentum; A3.2 converts energies. Of the two readings of the four-momentum, the covariant one agrees with A3.2 and the other does not (C2, C4). Without it, A3.4's sum over parts has no one observer, which is msg_1499's slip. Searched: the catalog ("the momentum of a part converted into the frame of the observer at infinite distance"; "the momentum an observer at infinite distance reads for a body, its energy times the term joining time and place added"; "convert momentum by the clock rate like energy A3.2"): nearest MSG:154, MSG:152, MSG:1283, MSG:1162, COL-9, DER:force-electrostatic-overlap/DERIVE-ROUTE-A:A3.2. None converts a momentum. Archives (`git grep -i -E "momentum.{0,60}(frame|convert|observer)…"`, both): msg_154, msg_341, msg_342, msg_400, msg_750, msg_801, msg_805. None states a conversion of momentum. NO CANDIDATE FOUND.

3. **Section 6's inputs: one unconverted mix, below every uncertainty.**
   - GM⊕ is TCG-compatible: the geocentric observer at infinite distance. ω from the ERA rate is per UT1 second: the Earth's clocks. They are combined without the conversion d(TT)/d(TCG) = 1 − L_G, with L_G = 6.969290134 × 10⁻¹⁰ (defining).
   - Converting changes X₁ by that relative amount: X₁ = 9.7630875886519215887 with ω per TCG second, and κ = −3.81027002597408 against −3.81027002331859. That is 0.0022 of X₁'s stated IERS uncertainty. Not load bearing. Named (CT-8).
   - GP-B's "yr" is in seconds of an unnamed clock (H-YR); the size of that conversion is not computed and is not load bearing.

### 4.3 Point 3: the exclusion

**At source.** WE-1 = −37.2 ± 7.2 mas/yr, 1σ (section 1).
- Removed by GP-B: the guide star's proper motion (−20.0 ± 0.1 WE), and general relativity's solar geodetic term (−16.2 ± 0.6 WE, an IMPORT inside the value).
- Modelled inside the 5.9 statistical part: the patch-effect misalignment and resonance torques, and the scale factor.
- **Is "the observation excludes that set of premises" exact?** Yes for the conjunction as the spin reading states it, with SUP added (CT-1): 0 against −37.2 ± 7.2 is 31/6 σ, and 181/36 to 191/36 σ with every leakage DA I allows.
- The derivation's own reservation stands. MIRROR-E and H-PLANE hold only with departures, whose size on S with FREE-T is set by c̃₊, which S does not fix; so the exclusion is of the conjunction with those two read as exact, or with c̃₊ bounded by another observation.
- In the rotor reading the zero is not carried (E5), so the rotor reading's exclusion needs the H_p terms bounded (N-2).
- "Not A3.4's at-once balance": AGREE. Section 6 keeps it, and so does the converted reading (4.2).

**Which single premise can fail, and what each would carry.** Each is dropped alone, with every other member kept. Rows marked "derived here" rest on my scripts and the stated argument; none is offered as the answer.

| Member dropped alone | Does a WE turn become possible? | What it would carry |
|---|---|---|
| H-BODIES (the unconverted reading) | yes: section 6's class keeps A3.1, A3.4 at once, R\*, pair entries, no handedness, a force v × B on steady arrangements; r_we = κX₁ | a momentum share held with each part (the entries' share, or E_A·ω converted, 4.2); one constant κ, anchored by WE-1 |
| H-PAIR | yes (E4): a degree-one force of general relativity's parity on the gyroscope, its reaction spread over the arrangement, each part's share at right angles to its own velocity; R\*, no work, no handedness, A3.4's total at once all kept | forces that depend on three or more parts at once; no constant fixed |
| FREE-T | yes, in the rotor reading only: c₋ of degree three or more in each velocity turns the axis out of Π (the deriver's c3) | a WE rate at least cubic in the Earth's turning, against section 6's rate proportional to J; coefficients not fixed. In the spin reading there is no description left to carry the spin |
| H-ISO | yes (E3) | a direction of the grid singled out; the rate would depend on the orbit's plane against that direction |
| H-NOWORK | no, not alone: with A3.1 and Theorem B's hypothesis (only the parts and light hold energy, potentials of the places), the pair's total work is zero, and with G odd each part's work is zero (the derivation's 4.3, last paragraph) | it can go only together with an entry of energy that depends on the velocities; on file that is section 6, which also drops H-BODIES |
| R\* | with no handedness: no (E1; the new terms, odd in the part's velocity and even in the others', keep σ-covariance, so the description stays σ-symmetric). With a handedness (S allows one): yes (E2) | a handed coupling EVEN in the turning: a WE that does not reverse when the turning reverses, and forces odd in the velocity from still bodies (DERIVE-GYRO-TURN's still-body zero, CG-9, rests on R) |
| SUP | the Earth–Sun arrangement changes in time and lies outside FREE-T's class; without SUP the solar part on S is not computed | not computed |
| K = 0 (on ROTOR-SPIN) | yes: K's WE average (GT-1) | K, not yet understood about a turning body |
| MIRROR-E, H-PLANE (as exact) | their departures, of size set by c̃₊ | not computed (the derivation says so) |

### 4.4 The coordinator's added question (msg_1504)

The author (7 December 2026, msg_1504, archived in `GR\chris_words\`, HINT): "I think it's a widening of the conservation axiom, but we'll see what the math says." It is held as a hint, never as a premise.

**Does the exclusion survive with R\* kept and one other member dropped?** No, for each of H-BODIES, H-PAIR, FREE-T (rotor reading), H-ISO and K: a WE turn becomes possible. Without SUP the comparison cannot be made on S at all. Yes, for H-NOWORK alone (table of 4.3). So the mathematics lets go of any one of those six, and not of H-NOWORK alone. Of the six:
- msg_1499's conversion already removes H-BODIES as read: 4.2.
- R\* itself, dropped alone, lets a WE in only with a handedness, and then only a WE even in the turning.

**If A3 were widened so that it gives R\* (or R on the reversible class), would GP-B exclude the widened axiom with the other premises as they are now?** Yes, the conjunction. The zero is computed with R\* among its premises, and whether R\* is UNTRACED or derived from a widened A3 changes no step of the computation. So the widened A3, together with the other premises as they are now, gives WE = 0 in the spin reading and is excluded at 31/6 σ. The other premises are:
- H-BODIES read unconverted;
- H-PAIR, H-NOWORK, H-ISO, FREE-T;
- MIRROR-E, H-PLANE, SUP;
- K = 0.

GP-B does **not** exclude the widened axiom by itself. Section 6's class has R\* (every L_pk is unchanged by the reversal) and A3.1 and A3.4 at every moment, at once, and gives WE = κX₁. The same holds for A3.4 read with each part's momentum converted into A's frame (4.2). The mathematics does not single out R\* as the member GP-B removes.

### 4.5 Point 4: κ

- **The value, from IERS Table 1.1 read at source.** κ = −3.81027002331859 ± 0.737471617416502 (15 digits shown). The ± is WE-1's 7.2 alone. It reproduces (section 3).
- **What the uncertainty statement omits.**
  - X₁'s relative uncertainty from E1 to E3 (3.21 × 10⁻⁷) leaves out the orbit, whose elements print no uncertainty. Half a unit of a's last printed digit (0.05 km) gives 2.13 × 10⁻⁵ on X₁, and e's gives 2.1 × 10⁻⁷. The deriver's own sensitivity run (a = a_E + 642 km, e = 0) differs by 3.10 × 10⁻³. Physics instruction 11 asks for an explicit decision on such an uncertainty (CT-7).
  - The GRS80 ω differs from the ERA rate by 2.01186 × 10⁻⁸ relative, not 2.0 × 10⁻⁹ (CT-6). The deriver's own X₁ with E5's ω (9.76308739903667) shows 2.0 × 10⁻⁸.
- **"An anchor, not a test": AGREE.** One observation fixes the one constant the class leaves; inside the class nothing predicts κ. A second observation of the same class would make κ testable. An example is the turn of an orbit's node from the Earth's turning, from the force μv × B on the orbiting body. No such observation is read here, and none is computed.
- **Is one κ at degree one the general form? For r_we on this path, yes, on H-DEG1, H-1R and ROUND-T.** The degree-one pair entries with 1/|r| that are unchanged by shifts, turns and the reversal are three: α v_p·v_k, β(v_p·r̂)(v_k·r̂), and a handed κ₃ r̂·(v_p × v_k), which turns allow without H-PAR. The β part differs from the α part by a gradient (e0), so only κ = α + β enters B. The κ₃ part's B lies along the normal on every reversing mirror plane (D4), so it gives no r_we. With other distance dependences, or entries of degree three or more, one κ is not the general form (the derivation says so). CT-9.
- **Does anything on file fix κ? No.** Catalog: searched "a pair energy that depends on the velocities of both parts, the coefficient of v_p dot v_k over r": nearest DER:doc6/RULERS_BY_POINT_AMOUNTS:h78503bdb, MSG:803, MSG:1351. Searched "the constant of the coupling between moving bodies, gravitomagnetic, frame dragging coefficient fixed": nearest OBJ:GEOMETRY:Q-e, MSG:803, MSG:804. Each read: none fixes κ.
- −4.015 is the comparison side only. κ's agreement with it (0.28σ), or with −4 (0.26σ), is no result.

### 4.6 Point 5: msg_1243 against R\* and A3.4

The author (3 December 2026, msg_1243), on why free motion is the same forwards and backwards: "They just are. Time symmetry I suppose. My gut feeling is that our definition of conservation laws it too narrow and needs to include this case." (HINT.)

Derived, not chosen:
- **Dropping R\* does not carry a momentum share.** R\* is a symmetry of the force law; dropping it adds no entry to A3.4's sum. Its new terms are odd in the part's own velocity and even in the others'. Without a handedness they keep the zero (E1). With one they give a WE even in the turning (E2), and they reach the still class too, where R is what removes the odd part.
- **Widening A3.4's momenta carries it.** Section 6's class, with the entries' shares in A3.4, keeps A3.1, A3.4 at once and R\*, and gives r_we = κX₁. In A's frame the share has the form of each part's own momentum converted (p = P + E_A·ω, 4.2), with R\* kept.
- So the mathematics puts the share on the momentum side of A3.4 (whose readings enter its sum), and is compatible with R\* kept. "Include this case" (time symmetry in the definition) does not by itself carry the share. A definition that carried both would hold R\* and A3.4's momenta as A reads them; that is section 6's class, which WE-1 does not exclude.
- No result here reads against the author's words.

### 4.7 Point 6: physics instruction 8

- **Named right.** Einstein's (52) of 1916 holds "t_μ^σ + T_μ^σ", the sums "der Energiekomponenten von Materie und Gravitationsfeld" (`FIELD_EQUATIONS_COMPARED.md` 3.3 quotes p. 807). His (8) of 1915 holds t_σ^λ. That is the premise that the clocks and rulers hold energy and momentum of their own. AGREE.
- **Where it stops, and two corrections (CT-10).**
  1. "Changes spread at the speed of light" is not on his printed pages. It is Document 6's premise E5 (IMPORT): "That his equations carry a change at the speed of light is premise E5 of Document 6 (IMPORT); it is not on the pages quoted here" (FIELD_EQUATIONS_COMPARED 3.3). GP-B's Earth turns steadily, so WE-1 bears on no clause about how fast a change spreads.
  2. Schiff's number is computed "using the linearized GR theory (weak field approximation" (DA I 2.2.1). There the source's momentum density sets the time–place part of the metric, and t_μ^σ does not enter the number. t_μ^σ is general relativity's placement of the share that the momentum balance needs. So what WE-1 bears on, in this work's terms, is a tilt set at degree one by the parts' momenta. The question is whether the share sits in the clocks and rulers (his t_μ^σ), with the entries (section 6), or inside each part's momentum as A reads it (E_A·ω, 4.2). The stationary observation does not decide between these placements. The derivation's 5.3 says so for two of them.
- κ's agreement with −4.015 is never a result. The derivation says so. AGREE.

---

## 5. T1's points 3 to 8

3. **The instance requirement, line by line.**
   - Section 5 substitutes GP-B into TB-5 (a general statement with a derivation, no Lean; G9: none needed). The case meets TB-5's hypotheses only with MIRROR-E and H-PLANE read as exact, and with SUP; the derivation names the departures. No physics is proved inside the case beyond SUP, which is a premise (CT-1).
   - Section 6 substitutes into the class's r_we = κX₁, which is derived for every round body turning rigidly and every Kepler path in a plane holding J (D1, D2). The Earth meets it on ROUND-T and KEPLER, both named.
   - Section 5 is the comparison of a general result with an observation, on which the exclusion's claim rests (G7 passes). Section 6 is the anchor physics instruction 10 names. The derivation's W = 0 is right in that sense. CHECK-GYRO-TURN's A7 concerned numbers no claim rested on; here the claims rest on them.
4. **Strength.** Stronger than the carrier: TB-1's "DERIVED" for f and h, and "only through the energies" (N-1); the rotor-reading zero (N-2). Weaker than the carrier: none found. Dropped condition: SUP (CT-1). Unnamed hypothesis: the frame of A3.4's readings (CT-2).
5. **The author's words.** Every quotation in the derivation is exact, compared in the archives (msg_576, msg_577, msg_1095, msg_1442 with the session's sentence he quoted, msg_1223, msg_1228). msg_1096 is cited by its session note, as archived. No result is said to read against his words. Alarm check: none.
6. **Instruction 8.** 4.7.
7. **The pull, in both directions.**
   - The derivation's "cannot" is TB-3b's "no odd pair force of the first degree … exists on these hypotheses". Its premises are listed and all are named. None is general relativity's description taken in. The one silent entry is the unconverted reading (CT-2), which is msg_1499's slip, not an import of general relativity.
   - In the other direction, nothing of the author's is put in by hand. The derivation stops at "where to look" for msg_1442.
8. **Both directions of the hypotheses under test.** The exclusion was tested by members of the class for each member dropped (E1 to E5, A3). The zero was tried against general relativity's parity (B1c, B2b): the contrast gives a WE turn, so the zero is not an artefact of the method.

---

## 6. Verdict per statement

| Id | Verdict | Carried by |
|---|---|---|
| TB-1 | AGREE AFTER CORRECTION (CT-4; N-1) | A3.1 to A3.3 for the entries and amounts; law (T) and CE-1 only without a tilt; script 3 |
| TB-2 | AGREE | A1; R\*; BOX |
| TB-3 | AGREE AFTER CORRECTION (CT-2) | A1, A2, A3 |
| TB-3b | AGREE | A3, A4 |
| TB-3c | AGREE (b a function of the place) | E5 without H_p; the deriver's c1, c1b, c2b |
| TB-4 | AGREE | C1 (exact) |
| TB-5, spin reading | AGREE | B1, B2a |
| TB-5, rotor reading | AGREE AFTER CORRECTION (CT-5; N-2) | E5 |
| Section 5, the zero and its σ | AGREE AFTER CORRECTION (CT-1, CT-3, CT-12) | script 2 (1) |
| Section 5, "excludes that set, not A3.4's at-once balance" | AGREE AFTER CORRECTION (CT-1, CT-3) | section 6; C3 |
| Section 6, κ and its class | AGREE AFTER CORRECTION (CT-6 to CT-9) | script 2 (2) to (4); D1 to D4 |
| Instruction 8, 5.3 and 7 | AGREE AFTER CORRECTION (CT-10) | FIELD_EQUATIONS_COMPARED 3.3; DA I |

---

## 7. Corrections (id, place, old, new, why)

**CT-1. SUP in the conjunction.** Places: section 3 (the table), 5.1, 5.2, section 0's GP-B bullet, 10 item 2.
- Add the row: "SUP | the WE turns from the Earth's turning, the Earth's still parts and the Sun add, and nothing else enters | IMPORT (DERIVE-GYRO-TURN's row; the Earth–Sun arrangement changes in time, outside FREE-T's class) | section 5".
- In 5.2 and section 0. Old: "excludes S ∪ {FREE-T} ∪ {MIRROR-E, H-PLANE}". New: "excludes S ∪ {FREE-T} ∪ {MIRROR-E, H-PLANE} ∪ {SUP}".
- In 5.2's member list, add ", SUP (IMPORT)".
- Why: both forms of the comparison rest on it (2.2 (a)).

**CT-2. The frame of the readings in A3.4's balance.**
- Section 2, notation: after "with velocities v_p read by the observer on the platform at each place", add: "In TB-3 and TB-5 every force, momentum and velocity is the reading of the observer on the platform at the part's place, and A3.4's balance adds these readings without converting them into A's frame (H-BODIES)."
- Section 3, row H-BODIES. Old: "the axiom's text, DEFINITION; listed because section 5 tests it together with the others". New: "UNTRACED: the derivation's reading of A3.4's "p_i(T) the momentum of body i" as each part's momentum as the observer on the platform at its place reads it, P = (H/C²)h(v, ·), summed in A's time without conversion. Converted by the conversion A3.2 uses for energy (the covariant components of the same four-momentum; −p_T = f·E), a part's momentum in A's grid is P + E_A·ω, exactly (CHECK-TURNING-BODY C2 to C4)."
- Why: msg_1499; A3.4's text does not name the reader; 4.2.

**CT-3. What WE-1 excludes and what it asks for.** Places: section 0 (the GP-B bullet's last sentence, and physics instruction 8's bullet), 5.2, 5.3 third bullet, 7.3, 8 item 1, 11 item 3.
- Old (5.2 and section 0): "it excludes reading that balance with the parts' own momenta alone, together with the other members". New: "it excludes reading that balance with each part's momentum as its own observer on a platform reads it, not converted into A's frame (H-BODIES), together with the other members; converted by the conversion A3.2 uses for energy, each part's momentum holds E_A·ω beside that reading, a share of section 6's kind".
- Old (5.3, 7.3, 8 item 1, 11 item 3): "a momentum share beyond the parts' own". New: "a momentum share beyond the parts' momenta as their own observers read them; in A's frame it has the form of each part's momentum converted (P + E_A·ω); whether it equals a sum of section 6's pair entries is not derived".
- Why: 4.2 (C3).

**CT-4. TB-1.** Places: section 0, 4.1 steps 2 and 3, and the sentence after the proof.
- Old: "**TB-1 (DERIVED; …)** … the same clock rate for both, for given rulers (DERIVE-CLOCK-EXIST)". New: "the entries and the amounts read: DERIVED. The clock rate and the rulers: carried by law (T) and CE-1 for a description without a tilt. A turning body's description has one (TB-2), and law (T) for a description with a tilt is not on file (FIELD_EQUATIONS_COMPARED section 0 item 1, NU-4). If law (T) is applied to it as a statement on the curvature of the whole description, T → −T maps the description with ω to the one with −ω, so f and h are the same for the arrangement and its reverse wherever the solution chosen commutes with the reversal. Uniqueness for given rulers and tilt is not carried."
- Old: "The clock rate, the rulers and every amount read about a body that turns are those of the body turning the other way; the turning enters them only through the energies of its parts." New: "… are those of the body turning the other way (with the condition above); the turning enters the amounts only through the energies of its parts, and, on law (T) extended to a description with a tilt, enters the clock rate also through the tilt, evenly: its time–time curvature holds it (R_TT = C⁴b²/2 at f = 1, flat rulers and a tilt of uniform curl b; CHECK-TURNING-BODY script 3)."
- Why: 2.2 (c). Narrowing N-1.

**CT-5. The rotor reading on FREE-T.** Places: section 0 (TB-3c, TB-5, GP-B bullets), 4.4's TB-3c paragraph ("Where b depends on the place only (as on FREE-T, TB-5 step 1)"), 4.6 step 3, 5.1, 10 item 5.
- Old: "(as on FREE-T, TB-5 step 1)". New: "(not on FREE-T: there b = (H_p/C²)B(x_p), and H_p = γ_pμ_pC² depends on the part's own speed)".
- Old (TB-5 step 3): "with B depending on the place only, so by TB-3c … no secular turn out of Π". New: "with b = (H_p/C²)B(x_p), which depends evenly on the part's own speed through H_p; so TB-3c's last sentence applies: the spin-even torque along the normal holds terms from H_p's dependence on the spin, and for a member of the class its closed-path mean is not zero (CHECK-TURNING-BODY E5). Its size for GP-B's rotors is not computed; it scales with the speeds over C and with B, which S with FREE-T does not fix."
- Old (5.1): "**In the rotor reading, for GP-B's rotors (spheres, H-SPHERE), the part of the WE drift that grows with time is zero**". New: "In the rotor reading, the part of the WE drift that grows with time is zero for the torques with H_p taken at zero spin; the terms from H_p's dependence on the spin are not computed."
- Why: 2.2 (d), E5. Narrowing N-2.

**CT-6.** Section 6, "The Earth's turning". Old: "the GRS80 nominal E5 differs by 2.0 × 10⁻⁹ relative". New: "differs by 2.0 × 10⁻⁸ relative (2.01186 × 10⁻⁸)". Why: script 2 (2). The derivation's own X₁ with E5 shows it.

**CT-7.** Section 6, "The number and the anchor". After "X₁'s own relative uncertainty from E1 to E3 is 3.21 × 10⁻⁷", add: "; the orbit's elements (E9) print no uncertainty. Half a unit of a's last printed digit (0.05 km) gives 2.13 × 10⁻⁵ on X₁ and e's 2.1 × 10⁻⁷; the run with a = a_E + 642 km and e = 0 differs by 3.10 × 10⁻³. No source on file prints an uncertainty for E9 (CHECK-GYRO-TURN read the press kit's values, printed without one), so the decision on it is the author's (THEORY_COMMON 2a); every candidate is far below WE-1's 19.4 per cent, so κ's ± does not depend on it." Why: physics instruction 11 (a number whose source prints no uncertainty needs an explicit decision, and says whose).

**CT-8.** Section 6, after ω. Add: "GM⊕ is TCG-compatible (IERS: "Unless otherwise stated, the values in Table 1.1 are TCG-compatible"), the geocentric observer at infinite distance; ω is per UT1 second, the Earth's clocks. Converted by d(TT)/d(TCG) = 1 − L_G (L_G = 6.969290134 × 10⁻¹⁰, defining), X₁ changes by that relative amount (κ = −3.81027002597408 against −3.81027002331859), below every uncertainty; named per msg_1499." Why: msg_1499; 4.2 item 3.

**CT-9.** Section 6, after step 1. Add: "Under turns without H-PAR the class also holds κ₃ r̂·(v_p × v_k)/|r|. Its B, 2κ₃ Σ r̂(r̂·v_k)/|r|², lies along the normal on every reversing mirror plane (CHECK-TURNING-BODY D4), so it gives no r_we, and r_we holds κ = α + β alone." Why: completeness of "one κ" (4.5).

**CT-10.** Section 0's instruction 8 bullet, 5.3 first bullet, 7.1, 7.3.
- Old: "the clocks and rulers hold energy and momentum of their own (his t_μ^σ, (52) of 1916), and changes spread at the speed of light, so the forces between bodies at one moment do not add to zero". New: "the clocks and rulers hold energy and momentum of their own (his t_μ^σ, (52) of 1916), so the forces between bodies at one moment need not add to zero; that his equations carry a change at the speed of light is Document 6's premise E5 (IMPORT, not on his printed pages), and GP-B's steady arrangement bears on no clause about how fast a change spreads. Schiff's number is computed in the linearized theory (DA I 2.2.1), with the source's momentum density in the time–place part of the metric; t_μ^σ does not enter the number, only the placement of the momentum balance's share."
- 5.3 second bullet. Old: "Its rate is of the first degree in the gyroscope's velocities and in the Earth's". New: "Its rate is of the first degree in the velocities of the rotor's parts (its spin) and in the Earth's".
- Why: 4.7.

**CT-11.** Section 3, the rows written "HYPOTHESIS". Old: "HYPOTHESIS". New: "HYPOTHESIS (a condition of the statement; as a statement about gravity, UNTRACED)" for H-PAIR, H-NOWORK, H-ISO, H-PAR, FREE-T, H-BOD-OFF, H-DEG1, H-1R, ROUND-T, KEPLER, H-AXIS, H-YR. For H-SPHERE: "OBSERVED (PRL: spheres; asphericity < 33 nm)". For MIRROR-E and H-PLANE: "OBSERVED with departures (5.1)". Why: PREMISE_RULE's six labels.

**CT-12.** Section 5.2, after the member list. Add: "Dropped one at a time with every other member kept: H-BODIES (section 6), H-PAIR (forces on three or more parts at once; CHECK-TURNING-BODY E4), FREE-T (rotor reading, c₋), H-ISO (E3), SUP and K each let a WE turn in. H-NOWORK alone does not (4.3, last paragraph: A3.1 with Theorem B's hypothesis returns it). R\* alone does not without a handedness (E1), and with one gives only a turn even in the turning (E2)." Why: brief point 3; the coordinator's question.

---

## 8. Narrowings, listed apart (what, where, why)

- **N-1. TB-1.**
  - What: "DERIVED" for the clock rate and the rulers about a turning body becomes "carried by law (T) and CE-1 where the description has no tilt; on a tilted description, on law (T) extended to it (not on file), with a solution that commutes with the reversal". "Only through the energies of its parts" is kept for the amounts and dropped for the clock rate on that extension.
  - Where: section 0 TB-1, 4.1, 7.2.
  - Why: F6.12 and CE-1 are stated for −C²f²dT² + h, FIELD_EQUATIONS_COMPARED says the system does not yet close for steady motion, and R_TT holds the tilt (script 3).
  - The premise of general relativity the weaker wording assumes: none. The narrowing is about this work's own law (T). The spin-reading zero needs only σ-symmetry of f and h, which holds on the reversal argument.
- **N-2. TB-5's rotor reading.**
  - What: "no secular r_we in the rotor reading, for every value of the Earth's moment of inertia" becomes "no secular r_we from the torques with H_p taken at zero spin; the terms from H_p's dependence on the spin give a member of the class a secular turn out of Π (E5), not computed for GP-B".
  - Where: section 0, TB-3c, TB-5, 5.1, 10 item 5.
  - Why: H_p = γμC² depends on the part's speed, so b is not a function of the place.
  - The exclusion stands on the spin reading, which is exact. Premise of general relativity assumed by the weaker wording: none.

No other result is weakened. The exclusion's σ, the exactness of the spin-reading zero, TB-3, TB-3b, TB-4 and κ keep their full strength.

## 9. Unfounded objections (the derivation's section 10, checked, and three added)

Items 1 to 6 of section 10: each answered where it says, with items 2 and 5 to read with CT-3 and CT-5. Added:

7. "WE-1 shows that momentum is not conserved at every moment, at once (A3.4)." Answered by section 6 and by 4.2: A3.4 holds at once in section 6's class, and with each part's momentum converted into A's frame. WE-1 excludes the unconverted reading together with the other members.
8. "GP-B shows that time symmetry (R\*) fails." Answered by 4.3 and E1: with no handedness, dropping R\* leaves the zero. R\* is kept by section 6's class, which WE-1 does not exclude.
9. "The zero is an artefact of the symmetry method." Answered by B1c and B2b: the same method with general relativity's parity gives a WE turn.

## 10. What is not yet understood (exact statements)

1. Which reading of a momentum A3.4 balances. A3.2 converts energies, and no statement on file converts a momentum. Of the two readings of the four-momentum, the covariant one agrees with A3.2 (C2 to C4).
2. Whether the converted share E_A·ω of a turning arrangement's description equals a sum of section 6's pair entries, and what sets the tilt at degree one (NU-4). κ is anchored, not derived.
3. Law (T) for a description with a tilt, and the uniqueness of f for given rulers and tilt.
4. The size of the H_p terms in the rotor reading for GP-B's rotors.
5. Carried from the derivation: FREE-T (NU-5), K about a turning body, R\* itself, the departures of MIRROR-E and H-PLANE on S.

## 11. For the author (told, not asked; plain words; not load bearing)

1. Gravity Probe B's −37.2 ± 7.2 mas/yr is 31/6 standard deviations from the zero that the derivation's set of premises gives. I recomputed the zero exactly. It does not depend on the Earth's moment of inertia, and the set is excluded.
2. One member of that set adds up each part's momentum as read by an observer standing at that part's own place, without converting it into the frame of the observer at infinite distance. This is the kind of slip your msg_1499 warns about ("remember how eintein forgot to adjust M"). Converted the way our axiom A3.2 converts energy, each part's momentum gains a term: its energy times the tilt that the turning gives the clocks. That term is the same kind of momentum share Gravity Probe B asks for. So the observation excludes the unconverted reading, not momentum conservation at once.
3. On msg_1504 ("I think it's a widening of the conservation axiom, but we'll see what the math says."), the mathematics says this. Time symmetry is not what Gravity Probe B removes: without a handedness, dropping it leaves the zero. An axiom widened to give time symmetry is excluded only together with the unconverted reading and the other premises. Read with converted momenta, or with a momentum share, it is not.
4. Its one constant κ = −3.81 ± 0.74 is fixed by the observation, an anchor. General relativity's printed number corresponds to −4.02. That is a comparison, not a confirmation.
5. Unreviewed laws and imports the results rest on: R\* (UNTRACED); H-PAIR, H-NOWORK, H-ISO, FREE-T and the unconverted reading of momenta (UNTRACED); SUP and the leakage bound (IMPORT); special relativity at a place (IMPORT reduced); the IERS values (observations with models inside); Schiff's formula for the comparison only. Weakened, with reasons: N-1 and N-2 (section 8).

**For Codex.** Nothing (a check).

## 12. Files and checks

- This file.
- `reviews\scripts\check_turning_general.py` and `check_turning_general_output.txt` (24 of 24 True; run at 05:31 PST).
- `check_turning_gpb.py` and `check_turning_gpb_output.txt`.
- `check_turning_ricci.py` and `check_turning_ricci_output.txt`.
- `check_turning_pdf_text.py` (its extracted text kept in the session's scratch folder only).
- `sources\fetched_turning_check\` (the GP-B PDF, its source archive and extracted files, the IERS chapter).
- Python 3.12.10, sympy 1.14.0, mpmath 1.3.0.
- No other file changed. No sub-agent, no Codex, no Lean.
- Checks, Mon 7 Dec 2026, from 05:40 PST:
  - `GR\project\tools\check_words.py` on this file, the four scripts and the three outputs: 0 in our own sentences, 0 in Lean names, 0 in the author's quoted words. One hit in this file (a verb the list replaces by "excludes") was reworded, and two comments of the scripts likewise; the GP-B script was run again and no number changed. By hand: none of the three words the brief excludes, and none of the other words of WORDS.md and THEORY_COMMON 5, occurs in our own sentences; "field" occurs only inside DA I's quoted words; "pull" only as T1's own heading for the trained pull.
  - `check_quotations.py` against `GR\chris_words\`: the author's quotations (msg_1243, msg_1499, msg_1504) are found word for word. The 15 stretches it lists are not his words: catalog search strings, the derivation's text and mine inside corrections, and Einstein's German as FIELD_EQUATIONS_COMPARED quotes it.
