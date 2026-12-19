# Candidates for the author, from the textbook check of the Collapse (axiom A5)

18 December 2026. Written by Claude (the second checker; not the lead).

**This is a list of candidates for the author.** Nothing in it has gone into a mapping document (`ideas.json`, `requirements.json` or any file of the mapping folder); a mapping entry waits on the author's word. **It does not say which side is right.** A difference from textbook physics is not an error of the document, and an agreement is not a result. Where the two differ, the burden is not on the document: each entry names the textbook's premise and the observation that could decide.

Sources: the mathematics `COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.4.md`; Codex's comparison `codex_check_v0.4\REPLY_textbook.md` (89 items claimed, 88 blocks; AGREES 26, AGREES IN A SPECIAL CASE 5, DISAGREES 1, SILENT 22, THE DOCUMENT STATES NOTHING 30 in the blocks, OUT OF THE DOCUMENT'S SCOPE 4); the second check `SECOND_CHECK_textbook_findings_2026-12-18.md` (this folder; 180 findings: 164 confirmed, 10 confirmed in part, none wrong, 6 not checked because they belong to general relativity). Every textbook place below is from memory; none was read at a source. General relativity is left out: not compared.

---

## Where the mathematics parts from textbook physics (confirmed by the second check)

### 1. Every outcome keeps the input's share-averaged total (N22b, with N22a and N22c)

- **The item.** N22b (MODEL PREMISE), with N22a (DEFINITIONS) and N22c (MATHEMATICS).
- **The document's statement, with its scope.** A finite set J of modes; b with Σ_j |b_j|² = 1; a reading q_j on each mode; wtotal(q, b) = Σ_j q_j |b_j|². A roll from b is e^{iφ}·e_j at one j with passes(j) and b_j ≠ 0 (N22a's own reading of OC's three names). N22b: for every conserved q, every outcome c that occurs from b has wtotal(q, c) = wtotal(q, b); and ROLLS-OCCUR: every roll from b occurs. N22c: then q_j = wtotal(q, b) at every passing j with b_j ≠ 0. The conserved totals are A3's: energy, momentum, electric charge, the signed baryon number. Scope: the setting `Roll`, which N22f quotes OC as calling "Retired as physics (RC-6: "the textbook projection collapse, which the author's model rules out")"; on the author's model it is NOT FIXED (N22f, N23a).
- **The textbook's statement.** For Q = Σ_j q_j |j⟩⟨j|, an ideal measurement in the mode basis gives j with probability |b_j|² and the value q_j; the mean over outcomes is Σ_j |b_j|² q_j; inputs with spread, Σ_j |b_j|²(q_j − q̄)² > 0, are states; a closed evolution with [H, Q] = 0 keeps the distribution of Q (U†P_qU = P_q), and keeps a single value only when the input has one. Places: Born, Z. Phys. 37, 863 (1926); von Neumann (1932), chapters III and VI; Lüders, Ann. Phys. (Leipzig) 8, 322 (1951); Nielsen and Chuang §2.2.5; Sakurai and Napolitano, chapter 2. One exception the textbook states: superpositions of different electric charges are not states (Wick, Wightman and Wigner, Phys. Rev. 88, 101 (1952); Aharonov and Susskind 1967 argue that it holds only relative to a reference body).
- **The exact difference.** On inputs whose occupied modes all pass: the document gives Σ_j |b_j|²(q_j − q̄)² = 0; the textbook admits a positive value for energy and for momentum. Instance, exact: b = (1/√2, 1/√2), q = (0, 2), both passing: q̄ = 1, spread 1; the textbook gives 0 or 2, each with probability 1/2, never 1; under N22b neither roll can occur, and with ROLLS-OCCUR the two premises have no outcome at this input. With an occupied mode that does not pass, the document's condition uses the mean over all occupied modes, so the mean over those that do not pass must equal the common reading of those that pass. For electric charge there is no difference (the exception above gives every outcome the input's one charge). For baryon number textbooks differ; left open.
- **The textbook's premise it rests on.** (a) Every unit vector of the state space is a possible state, except for electric charge: a postulate. (b) Born's postulate and the projection postulate: postulates. (c) Conservation as a property of the distribution of a total under the closed evolution, and of each event only for an input with one value: derived from the Schrödinger equation (a postulate) and [H, Q] = 0. The textbook has no premise that each event keeps the input's mean.
- **The observation that could decide.** A closed system prepared with two passing occupied values E_1 ≠ E_2 of its energy (or two of its momentum), shares p and 1 − p with 0 < p < 1, and the total registered event by event. Textbook: E_1 in a fraction p of the events, E_2 in the rest, the mean Ē = pE_1 + (1 − p)E_2 in none (E_1 < Ē < E_2). Document: under N22b no roll occurs at this input; with ROLLS-OCCUR the two premises have no outcome there. **Not on file.** On file and not deciding: Hofstadter and McIntyre, Phys. Rev. 78, 24 (1950) (`premise.json`, read in full text): single scattering events of gamma rays, the two pulses within ±1.5×10⁻⁸ second of the set delay; it registers agreement in time, and its input is not prepared with two values of a total.
- **Statement or reading.** N22b is a statement of the document (a MODEL PREMISE; A3 is "the author's AXIOM (msg_963, msg_966)"). The roll as a unit vector is the document's reading of OC's names (N22a). The setting is retired as physics (N22f).
- **Verdict.** PARTLY: confirmed for energy and momentum; not a difference for electric charge.

### 2. A collapse as one point of a set of events (N1e and N11a, at Levels 2 and 3)

- **The item.** N1e (DEFINITION, from P2 M8), N11a (DEFINITION by reference), N11b (MATHEMATICS).
- **The document's statement, with its scope.** Ω a finite set of events (Level 2) or of pairs (event, point of G/H) (Level 3); a collapse is a point o ∈ Ω; at step 0 the wave from it is 1 at o and 0 at every other point of Ω, events of Ω at other values of t included. The step index n is not the time t (N11's DIFFERENCE). The odds of N1a are over labels O, which no file joins to Ω (N1g).
- **The textbook's statement.** The outcomes of a position measurement are places at the time of the measurement; t is the parameter of ψ(x, t), not an outcome; probabilities over places are normalized at each t; no self-adjoint time is conjugate to a Hamiltonian bounded below (Pauli, *Handbuch der Physik* 24/1 (1933)). The time at which a detector registers a particle is handled outside the projective postulate (Muga and Leavens, Phys. Rep. 338, 353 (2000)). No textbook outcome is a point of G/H.
- **The exact difference.** When Ω holds events at two or more values of t, the document's set of outcomes includes t and the textbook's has no such set. When every event of Ω has one value of t (Level 2), the two agree exactly. At Level 3 the textbook has no equivalent.
- **The textbook's premise it rests on.** Time is the parameter of the evolution, not an observable: a postulate of nonrelativistic quantum mechanics; Pauli's argument is a result derived from a spectrum bounded below.
- **The observation that could decide.** Single registrations of one kind of particle, each with a place and a time, and their frequencies over pairs (place, time). Textbook: |ψ(x, T)|² at each T, normalized at each T; the times treated apart. Document: odds over events are premise 2's (its M3d), not this document's. **Not on file** (Bach and others 2013 prints no numbers per place and no times; Wen and others 2026 gives a distribution over places at one time).
- **Statement or reading.** A DEFINITION of the document, taken from P2; with the author's sentence S11 (msg_2150): "At every collapse, the wave function is at on place in x,y,z,t." This is the boundary L4 of premise 2 (`..\..\mapping\CANDIDATES_from_premise2_textbook_check_2026-12-18.md`), seen from the Collapse.
- **Verdict.** PARTLY: confirmed for Ω with events at two or more values of t, and at Level 3; Codex's special case holds only when Ω lies at one t.

---

## Where the textbook has a statement and the document's side is NOT FIXED or NOT STATED ON FILE

No difference stands in the mathematics for these. Each would stand only under an identification that the document does not make. Listed so that the author can see them; nothing here fills the items.

- **K1. Successive collapses never leave the configuration where it was (N2d, N16d, with N2f's proof: (0, 0) is not a passing step).** Textbook: an immediately repeated ideal measurement leaves the state as it was, P(a′ | a) = δ_{aa′} (Lüders 1951), and measurements may be as close as one likes: with n equally spaced ideal measurements in a π pulse the chance of the upper level at the end is ½(1 − cosⁿ(π/n)), exactly 1, 1/2, 3/8 for n = 1, 2, 4. The two part only if a registration is a collapse (a model part in `premise.json`), the textbook state is the document's packet, and the textbook overlap is the pairing; the physical pairing is NOT FIXED (N16e), and η is NOT FIXED (N2j). Observation: Itano, Heinzen, Bollinger and Wineland, Phys. Rev. A 41, 2295 (1990). Not on file.
- **K2. Earlier frames (N3a, N15a; the author's S15).** Textbook: an update acts from the time of the measurement on; a later outcome leaves the marginal of an earlier one as it was, Σ_b p(a, b) = p(a). The type of N3a allows a change at an earlier frame and requires none (N15a); which earlier readings a collapse keeps is NOT FIXED (N15b). The author's sentence "collapse changes things in the past, future and present" (S15) has no mathematics in the document. Observation: a durable reading made before T, read again after T. Not on file.
- **K3. One reading T at separated places (N14a, N14b).** Special relativity (Einstein 1905, §§1 and 2): two separated events with Δt = 0 in one frame have Δt′ = −γvΔx/c² in another. Whose time T is across separated bodies is NOT FIXED (N14b). The document's section 10 lists this premise among those of general relativity, as OC names them; it is not developed here. The files name "clocked onsets at separated sites" and "the swapped-site comparison" (section 10, item 6): named only, no reading on file.
- **K4. One-mode packets (N25a, N25b).** Textbook: a state with one wave vector and one frequency in a closed box is a state, and measurements on it are allowed. Under N25a with N25b (ii) the collapse does not act on such a packet. Where it acts is NOT FIXED (N17c). Not on file.
- **K5. The frame of NEAREST (N10a).** Textbook (special relativity): no inertial frame moves with a massless particle. N10a does not say which particles it covers. No deciding observation known to me.

---

## Mathematics of the document with no textbook equivalent (short list)

From Codex's list A, confirmed (two rows in part; the nearest textbook statements are in the second check, section 3):
- NEAREST: each step a least passing step, measured by ‖x‖ + c|t| in the frame that moves with the particle (N2d, N10a); the passing set {|A_k| ≤ η} as the set of successors (N2d, N16d); the attained least value as a collapse length (N2e, N2f); SUCC-OPT does not give NEAREST when d_c takes two values on a passing set (N2g).
- A next step exists wherever the collapse acts (N25a), which excludes packets of one wave vector and one frequency (N25b).
- One time T and one label o for every block and every frame; the event acting on the whole map F → W_i (N1b, N3a, N3b); one label reaches at most |Choice| configurations against |Choice|^{|F|} for separate draws (N3c).
- Separate maps per block with one shared label (N20a, N20b); the two families of per-space and per-dimension maps (N19a to N19c).
- The chance as a function h of the share, with three premises (N1d) (the theorem is shared; its use as the ground of the odds is not).
- The second form of the odds with a local factor w (N6a to N6d), and REGION-ACTION (N6c); the ratio test for another wave (N21b).
- The Geometry E × G/H with H of nine elements, its nine representatives, and the moves of one factor (N8b, N11b, N19d); a collapse as one point of a set of events or of event–internal pairs (N1e, N11a).
- Every outcome keeps the input's total (N22b): also candidate 1.
- The turn factors of the sum over paths (section 0): in part; the textbook's sum over zig-zag paths has a factor per turn in one coordinate (Feynman and Hibbs, problem 2-6).

## Textbook statements the document uses without naming them as the textbook's (short list)

From Codex's list D, confirmed (two in part), each with the sentence of the document that uses it:
- Born's postulate on the passing outcomes: N1a, "odds(o) = ‖B_o‖²/Q_pass".
- Conditioning: N2b, "Q_o = P_o/s for o ∈ K".
- Kolmogorov's additivity, nonnegativity and normalization, written for a function of the share: N1d (1) to (3).
- The sum over paths of products of steps (Feynman 1948): section 0, "the sums G_n^τ(b, a) over all paths".
- The point source, the kernel's value at zero time: N1f.
- The centre of a set of places and the position mean: N12a, N23b (ii).
- The normalized overlap: N16a; plane-wave modes e^{i(k·x − ωt)}: section 0's pairing.
- The mean of a quantity diagonal in the mode basis: N22a, "wtotal(q, b) = Σ_j q_j |b_j|²".
- Independence as the product of the marginals: N20b; the geometric survival: N24a, N24b; additive totals: N14a.
- In part: the rank-one projective outcome (N22a's roll) is named as the textbook's in N22f ("the textbook projection collapse").
- In part: the group names SU(2) × SU(3) × U(1) (section 0), with the factors named spin, colour and electric (N8b, N19d). The textbook's Standard Model gives its SU(2) factor to weak isospin and its U(1) factor to weak hypercharge, with Q = T₃ + Y/2, and puts spin in the rotation group of space; its global form is a quotient by a central subgroup of order 6, where H here has order 9 and is not central. These belong to the Geometry premise and are not candidates of this premise.

*Written by Claude (the second checker of the Collapse's textbook comparison).*
